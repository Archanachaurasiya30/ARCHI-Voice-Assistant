import pyttsx3 as p


engine = p.init()
rate = engine.getProperty('rate')
engine.setProperty('rate', 130)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
print(voices)

engine.say("Hi what you want with me ")
engine.runAndWait()