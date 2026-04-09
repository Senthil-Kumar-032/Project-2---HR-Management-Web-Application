import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login(driver, wait):
    # Perform login with valid credentials
    driver.get("https://opensource-demo.orangehrmlive.com")
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    wait.until(EC.url_contains("dashboard"))


def test_tc4_menu(driver):
    # Verify all menu items are visible
    wait = WebDriverWait(driver, 10)
    login(driver, wait)

    menu_items = ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info", "Performance", "Dashboard"]

    for item in menu_items:
        el = driver.find_element(By.XPATH, f"//span[text()='{item}']")
        assert el.is_displayed()


def test_tc5_create_user(driver):
    # Create a new user in Admin module
    wait = WebDriverWait(driver, 10)
    login(driver, wait)

    driver.find_element(By.XPATH, "//span[text()='Admin']").click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()=' Add ']"))).click()

    dropdowns = wait.until(EC.presence_of_all_elements_located(
        (By.XPATH, "//i[contains(@class,'oxd-select-text--arrow')]")
    ))

    # Select User Role
    dropdowns[0].click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='listbox']//span"))).click()

    # Select Status
    dropdowns[1].click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='listbox']//span"))).click()

    # Select Employee
    emp = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@placeholder='Type for hints...']")
    ))
    emp.send_keys("a")
    time.sleep(2)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@role='listbox']//span"))).click()

    # Enter Username and Password
    username = "user" + str(random.randint(1000, 9999))
    password = "Password123!"

    driver.find_element(By.XPATH, "//label[text()='Username']/../following-sibling::div//input").send_keys(username)
    driver.find_element(By.XPATH, "(//input[@type='password'])[1]").send_keys(password)
    driver.find_element(By.XPATH, "(//input[@type='password'])[2]").send_keys(password)

    # Save user
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    wait.until(EC.url_contains("viewSystemUsers"))

    assert "viewSystemUsers" in driver.current_url


def test_tc6_verify_user(driver):
    # Verify user table is displayed
    wait = WebDriverWait(driver, 10)
    login(driver, wait)

    driver.find_element(By.XPATH, "//span[text()='Admin']").click()

    table = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//div[@class='oxd-table-body']")
    ))

    assert table.is_displayed()