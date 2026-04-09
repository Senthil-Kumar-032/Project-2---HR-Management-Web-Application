from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LeavePage(BasePage):

    # Navigation locator
    LEAVE_MENU = (By.XPATH, "//span[text()='Leave']")

    # Assign Leave submenu locator
    ASSIGN_LEAVE_LINK = (By.XPATH, "//a[text()='Assign Leave']")

    # Form fields locators
    EMPLOYEE_NAME_INPUT = (By.XPATH, "//label[text()='Employee Name']/../..//input")
    EMPLOYEE_DROPDOWN_OPTION = (By.XPATH, "//div[@role='option']//span")

    LEAVE_TYPE_DROPDOWN = (By.XPATH, "//label[text()='Leave Type']/../..//div[contains(@class,'oxd-select-text')]")
    LEAVE_TYPE_OPTION = (By.XPATH, "//div[@role='listbox']//span[text()='{leave_type}']")

    FROM_DATE_INPUT = (By.XPATH, "//label[text()='From Date']/../..//input")
    TO_DATE_INPUT = (By.XPATH, "//label[text()='To Date']/../..//input")

    ASSIGN_BTN = (By.XPATH, "//button[@type='submit']")

    # Success / validation locators
    SUCCESS_TOAST = (By.XPATH, "//div[contains(@class,'oxd-toast--success')]")
    LEAVE_LIST_LINK = (By.XPATH, "//a[text()='Leave List']")
    TABLE_ROW = (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")

    def go_to_leave(self):
        # Open Leave menu
        self.click(self.LEAVE_MENU)

    def go_to_assign_leave(self):
        # Navigate to Assign Leave page
        self.go_to_leave()
        self.click(self.ASSIGN_LEAVE_LINK)

    def select_employee(self, employee_name):
        # Enter employee name and select from dropdown
        self.enter_text(self.EMPLOYEE_NAME_INPUT, employee_name)
        self.click(self.EMPLOYEE_DROPDOWN_OPTION)

    def select_leave_type(self, leave_type):
        # Select leave type from dropdown
        self.click(self.LEAVE_TYPE_DROPDOWN)
        option_locator = (
            By.XPATH,
            f"//div[@role='listbox']//span[text()='{leave_type}']"
        )
        self.click(option_locator)

    def set_from_date(self, date_str):
        # Enter From date
        self.enter_text(self.FROM_DATE_INPUT, date_str)

    def set_to_date(self, date_str):
        # Enter To date
        self.enter_text(self.TO_DATE_INPUT, date_str)

    def submit_assign_leave(self):
        # Click Assign button
        self.click(self.ASSIGN_BTN)

    def is_success_toast_visible(self):
        # Check if success toast appears
        try:
            self.is_visible(self.SUCCESS_TOAST)
            return True
        except Exception:
            return False

    def assign_leave(self, employee_name, leave_type, from_date, to_date):
        # Complete leave assignment flow
        self.go_to_assign_leave()
        self.select_employee(employee_name)
        self.select_leave_type(leave_type)
        self.set_from_date(from_date)
        self.set_to_date(to_date)
        self.submit_assign_leave()
        return self.is_success_toast_visible()