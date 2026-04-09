from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_tc7_forgot_password(driver):
    # Validate forgot password functionality
    wait = WebDriverWait(driver, 10)

    driver.get("https://opensource-demo.orangehrmlive.com")

    # Click Forgot Password
    wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//p[contains(@class,'orangehrm-login-forgot-header')]")
    )).click()

    # Enter username and submit
    driver.find_element(By.NAME, "username").send_keys("Senthil")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Verify redirect
    wait.until(EC.url_contains("sendPasswordReset"))
    assert "sendPasswordReset" in driver.current_url


def test_tc8_my_info(driver):
    # Verify My Info menu and submenu
    wait = WebDriverWait(driver, 10)

    login = LoginPage(driver)
    dashboard = DashboardPage(driver)

    # Login to application
    login.load()
    login.login("Admin", "admin123")

    # Wait for dashboard
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//h6[text()='Dashboard']")
    ))

    # Navigate and verify submenu
    dashboard.open_menu("My Info")
    dashboard.verify_submenu("Personal Details")