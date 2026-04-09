from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    # Locators for login page
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.XPATH, "//button[@type='submit']")
    ERROR_MSG = (By.XPATH, "//p[contains(@class,'alert')]")

    def load(self):
        # Open login page
        self.driver.get("https://opensource-demo.orangehrmlive.com")

    def login(self, username, password):
        # Perform login action
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def is_login_success(self):
        # Check if redirected to dashboard
        return "dashboard" in self.driver.current_url

    def is_error_displayed(self):
        # Check if error message is visible
        return self.is_visible(self.ERROR_MSG)