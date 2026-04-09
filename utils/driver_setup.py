from selenium import webdriver

def get_driver():
    # Initialize Chrome browser with options
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    # Launch browser
    driver = webdriver.Chrome(options=options)

    # Apply implicit wait
    driver.implicitly_wait(10)

    return driver