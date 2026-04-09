from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AdminPage(BasePage):

    # Locators for Admin module
    ADMIN_MENU = (By.XPATH, "//span[text()='Admin']")
    ADD_BTN = (By.XPATH, "//button[text()=' Add ']")
    USERNAME_FIELD = (By.XPATH, "//label[text()='Username']/../following-sibling::div//input")

    def go_to_admin(self):
        # Navigate to Admin menu
        self.click(self.ADMIN_MENU)

    def click_add_user(self):
        # Click on Add User button
        self.click(self.ADD_BTN)

    def verify_user_field(self):
        # Check if Username field is visible
        return self.is_visible(self.USERNAME_FIELD)