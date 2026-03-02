from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import BASE_UI_URL, USERNAME, PASSWORD


class LoginPage:
    USERNAME_INPUT = (By.ID, "Username")
    PASSWORD_INPUT = (By.ID, "Password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_ITEMS = (By.CSS_SELECTOR, ".validation-summary-errors li")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        """
        Opens the login page and waits for the username field to be visible.
        """
        self.driver.get(BASE_UI_URL)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT))

    def set_username(self, username: str):
        """
        Sets the username field.
        """
        el = self.driver.find_element(*self.USERNAME_INPUT)
        el.clear()
        el.send_keys(username)

    def set_password(self, password: str):
        """
        Sets the password field.
        """
        el = self.driver.find_element(*self.PASSWORD_INPUT)
        el.clear()
        el.send_keys(password)

    def click_login(self):
        """
        Clicks the login button.
        """
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username: str = USERNAME, password: str = PASSWORD):
        """
        Performs a full login sequence using the provided or default credentials.
        """
        self.open()
        self.set_username(username)
        self.set_password(password)
        self.click_login()

    def get_error_text(self) -> str:
        """
        Returns the first validation error message displayed on the login page.
        """
        elems = self.driver.find_elements(*self.ERROR_ITEMS)
        return elems[0].text if elems else ""
