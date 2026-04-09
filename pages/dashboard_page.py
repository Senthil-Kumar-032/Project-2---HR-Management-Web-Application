from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class DashboardPage(BasePage):

    # Locators for main menu items
    MENU_ITEMS = [
        (By.XPATH, "//span[text()='Admin']"),
        (By.XPATH, "//span[text()='PIM']"),
        (By.XPATH, "//span[text()='Leave']"),
        (By.XPATH, "//span[text()='Time']"),
        (By.XPATH, "//span[text()='Recruitment']"),
        (By.XPATH, "//span[text()='My Info']")
    ]

    def verify_menu_items(self):
        # Verify all menu items are visible
        for item in self.MENU_ITEMS:
            assert self.is_visible(item)

    def open_menu(self, menu_name):
        # Open a specific menu using name
        locator = (By.XPATH, f"//span[text()='{menu_name}']")
        self.click(locator)

    def verify_submenu(self, submenu_name):
        # Check if submenu is visible
        locator = (By.XPATH, f"//a[text()='{submenu_name}']")
        assert self.is_visible(locator)

    def click_submenu(self, submenu_name):
        # Click on a submenu
        locator = (By.XPATH, f"//a[text()='{submenu_name}']")
        self.click(locator)