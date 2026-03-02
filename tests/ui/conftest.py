import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from ui.pages.login_page import LoginPage
from ui.pages.dashboard_page import DashboardPage


@pytest.fixture(scope="session")
def driver():
    """
    Provides a single Chrome WebDriver instance for the entire UI test session.
    """
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # Enable for CI environments if needed

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    """
    Returns a LoginPage instance for tests that interact only with the login screen.
    """
    return LoginPage(driver)


@pytest.fixture
def dashboard_page(driver):
    """
    Logs into the application and returns a DashboardPage instance.
    Ensures a clean session before each test.
    """
    driver.delete_all_cookies()
    driver.get("https://wmxrwq14uc.execute-api.us-east-1.amazonaws.com/Prod/Account/Login")

    login = LoginPage(driver)
    login.login()

    return DashboardPage(driver)
