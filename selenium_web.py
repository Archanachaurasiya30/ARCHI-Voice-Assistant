from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait


class infow:

    def __init__(self):

        options = Options()

        options.binary_location = (
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        )

        self.driver = webdriver.Chrome(options=options)


    def get_info(self, query):

        try:

            self.driver.get("https://www.wikipedia.org")

            wait = WebDriverWait(self.driver, 10)

            search = wait.until(
                lambda d: d.find_element(By.ID, "searchInput")
            )

            search.send_keys(query)

            search.send_keys(Keys.ENTER)

            print("Searching on Wikipedia:", query)

            input("Press Enter to close browser...")

        finally:

            self.driver.quit()
