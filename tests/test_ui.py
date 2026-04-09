import pytest
import logging
import random
import string
from datetime import datetime, timedelta

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.leave_page import LeavePage
from utils.driver_setup import get_driver

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@pytest.fixture()
def driver():
    # Setup and teardown browser
    driver = get_driver()
    yield driver
    driver.quit()


# =========================
# HELPERS
# =========================
def wait_for_dashboard(driver, wait):
    # Wait until dashboard is loaded
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//h6[text()='Dashboard']")
    ))


def select_random_employee(driver, wait):
    # Select employee from autocomplete
    emp = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Type for hints...']")
    ))

    for _ in range(5):
        prefix = random.choice(string.ascii_lowercase)
        emp.clear()
        emp.send_keys(prefix)

        try:
            options = WebDriverWait(driver, 5).until(
                lambda d: d.find_elements(By.XPATH, "//div[@role='option']//span")
            )
            if options:
                options[0].click()
                return
        except:
            continue

    raise Exception("No employee found")


def get_weekday_date(days_ahead=2):
    # Generate weekday date (skip weekends)
    date = datetime.today() + timedelta(days=days_ahead)
    while date.weekday() >= 5:
        date += timedelta(days=1)
    return date.strftime("%Y-%m-%d")


# =========================
# TC9
# =========================
def test_tc9_assign_leave(driver):
    # Assign leave and validate success
    wait = WebDriverWait(driver, 20)

    login = LoginPage(driver)
    login.load()
    login.login("Admin", "admin123")

    wait_for_dashboard(driver, wait)

    leave = LeavePage(driver)
    leave.go_to_leave()
    leave.click(leave.ASSIGN_LEAVE_LINK)

    select_random_employee(driver, wait)

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//label[text()='Leave Type']")
    ))

    leave.select_leave_type("CAN - FMLA")

    date_value = get_weekday_date(2)

    from_date = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//input[contains(@placeholder,'yyyy')])[1]")
    ))
    to_date = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//input[contains(@placeholder,'yyyy')])[2]")
    ))

    # Enter dates
    for field in [from_date, to_date]:
        field.click()
        field.send_keys(Keys.CONTROL + "a")
        field.send_keys(Keys.DELETE)
        field.send_keys(date_value)

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Handle optional popup
    try:
        ok_btn = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//button[normalize-space()='Ok']")
        ))
        driver.execute_script("arguments[0].click();", ok_btn)
    except:
        pass

    # Validate success message
    success_toast = wait.until(EC.visibility_of_element_located(
        (By.XPATH, "//div[contains(@class,'oxd-toast-content--success')]")
    ))

    assert "Success" in success_toast.text
    logger.info("TC9 PASSED")


# =========================
# TC10
# =========================
def test_tc10_claim_request(driver):
    # Create claim request and validate
    wait = WebDriverWait(driver, 20)

    login = LoginPage(driver)
    dashboard = DashboardPage(driver)

    login.load()
    login.login("Admin", "admin123")

    wait_for_dashboard(driver, wait)

    dashboard.open_menu("Claim")

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[contains(text(),'Assign')]"))
    ).click()

    select_random_employee(driver, wait)

    # Select event
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//i[contains(@class,'oxd-select-text--arrow')])[1]")
    )).click()

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//div[@role='option'])[2]")
    )).click()

    # Select currency
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "(//i[contains(@class,'oxd-select-text--arrow')])[2]")
    )).click()

    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//span[text()='Indian Rupee']")
    )).click()

    # Submit claim
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Validate success field
    success_field = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@disabled and contains(@class,'oxd-input')]")
    ))

    assert success_field.is_displayed()
    logger.info("TC10 PASSED")