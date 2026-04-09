import time
from selenium.webdriver.common.by import By
from utils.excel_reader import get_login_data, write_result


def test_tc1_login_excel(driver):
    # Data-driven login using Excel
    file_path = "data/test_data.xlsx"
    data = get_login_data(file_path)

    for i, (username, password) in enumerate(data, start=2):
        # Start fresh session
        driver.delete_all_cookies()
        driver.get("https://opensource-demo.orangehrmlive.com")
        time.sleep(2)

        # Handle empty values
        username = "" if username is None else str(username)
        password = "" if password is None else str(password)

        # Perform login
        driver.find_element(By.NAME, "username").send_keys(username)
        driver.find_element(By.NAME, "password").send_keys(password)
        driver.find_element(By.XPATH, "//button[@type='submit']").click()

        try:
            # Check login success
            if "dashboard" in driver.current_url:
                write_result(file_path, i, "Login Successful")

                # Logout after success
                driver.find_element(By.XPATH, "//span[@class='oxd-userdropdown-tab']").click()
                time.sleep(1)
                driver.find_element(By.XPATH, "//a[text()='Logout']").click()
                time.sleep(1)
            else:
                write_result(file_path, i, "Invalid Credentials")

        except:
            write_result(file_path, i, "Invalid Credentials")


def test_tc2_home_url(driver):
    # Verify application URL and title
    url = "https://opensource-demo.orangehrmlive.com"
    driver.get(url)

    assert url in driver.current_url
    assert driver.title != ""


def test_tc3_login_fields(driver):
    # Verify login fields are visible
    driver.get("https://opensource-demo.orangehrmlive.com")

    username = driver.find_element(By.NAME, "username")
    password = driver.find_element(By.NAME, "password")

    assert username.is_displayed()
    assert password.is_displayed()