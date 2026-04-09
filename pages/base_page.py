from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        # Initialize driver and wait
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        # Wait and click element
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def enter_text(self, locator, text):
        # Enter text into input field
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def is_visible(self, locator):
        # Check if element is visible
        return self.wait.until(EC.visibility_of_element_located(locator))