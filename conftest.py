import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run browser in headless mode")


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--start-maximized")

    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()
