from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    def login(self, username="standard_user", password="secret_sauce"):
        self.driver.get(self.URL)
        self.visible((By.ID, "user-name")).send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
