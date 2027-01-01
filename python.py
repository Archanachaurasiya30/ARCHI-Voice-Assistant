import pyttsx3 as p
import speech_recognition as sr

from selenium_web import infow


# ---------------------------------
# TEXT TO SPEECH FUNCTION
# ---------------------------------

def speak(text):

    print("ARCHI:", text)

    engine = p.init('sapi5')

    engine.setProperty('rate', 130)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')

    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
    else:
        engine.setProperty('voice', voices[0].id)

    try:
        engine.say(text)
        engine.runAndWait()

    finally:
        engine.stop()


# ---------------------------------
# SPEECH RECOGNITION FUNCTION
# ---------------------------------

def listen():

    r = sr.Recognizer()

    with sr.Microphone() as source:

        print("\nListening...")

        r.adjust_for_ambient_noise(source, duration=1)

        try:

            audio = r.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

            print("Recognizing...")

            text = r.recognize_google(
                audio,
                language="en-IN"
            )

            print("You:", text)

            return text.lower()

        except sr.WaitTimeoutError:

            print("No voice detected.")
            return ""

        except sr.UnknownValueError:

            print("Could not understand voice.")

            speak("Sorry sir, I could not understand your voice. Please repeat.")

            return ""

        except sr.RequestError:

            speak("Internet connection problem.")

            return ""


# ---------------------------------
# INFORMATION SEARCH FUNCTION
# ---------------------------------

def search_information(query):

    if not query:

        speak("Please tell me the topic.")

        query = listen()

    if query:

        speak("Searching information about " + query)

        assist = infow()

        assist.get_info(query)


# ---------------------------------
# WELCOME MESSAGE
# ---------------------------------

speak("Hello sir, my name is Archi. I am your voice assistant. How are you?")


# ---------------------------------
# FIRST RESPONSE
# ---------------------------------

text1 = listen()

if "what about you" in text1 or "how about you" in text1:

    speak("I am having a good day sir")

elif "how are you" in text1:

    speak("I am fine sir. Thank you for asking.")

elif "hello" in text1 or "hi" in text1:

    speak("Hello! How can I help you?")

else:

    speak("I am fine sir. Thank you for asking.")

speak("What can I do for you?")


# ---------------------------------
# MAIN ASSISTANT LOOP
# ---------------------------------

while True:

    try:

        text2 = listen()

        if not text2:
            continue

        # EXIT COMMAND

        if "exit" in text2 or "quit" in text2 or "stop" in text2:

            speak("Goodbye sir. Have a nice day.")

            break


        # INFORMATION COMMAND

        elif "information" in text2:

            speak("You need information related to which topic?")

            infor = listen()

            search_information(infor)


        # DIRECT SEARCH COMMAND

        elif "search" in text2:

            infor = text2.replace("search topic", "")
            infor = infor.replace("search", "")
            infor = infor.strip()

            search_information(infor)


        # GREETING COMMAND

        elif "hello" in text2 or "hi" in text2:

            speak("Hello sir. How can I help you?")


        # HOW ARE YOU COMMAND

        elif "how are you" in text2:

            speak("I am fine sir. Thank you for asking.")


        # WHAT ABOUT YOU COMMAND

        elif "what about you" in text2 or "how about you" in text2:

            speak("I am having a good day sir.")


        # UNKNOWN COMMAND

        else:

            speak("Sorry sir, I did not understand. Please try again.")


    except KeyboardInterrupt:

        speak("Assistant is shutting down. Goodbye!")

        break

    except Exception as e:

        print("Error:", e)

        speak("Sorry sir, something went wrong.")
