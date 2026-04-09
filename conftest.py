import pytest
from utils.driver_setup import get_driver


@pytest.fixture
def driver():
    # Setup browser before test
    driver = get_driver()

    yield driver  # Provide driver to test

    # Close browser after test
    driver.quit()