from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:
    TABLE = (By.ID, "employeesTable")
    ADD_BUTTON = (By.ID, "add")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href*='LogOut']")
    HEADER = (By.TAG_NAME, "header")

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_loaded(self) -> bool:
        """
        Returns True when the dashboard table is present and visible.
        """
        self.wait.until(EC.presence_of_element_located(self.TABLE))
        return len(self.driver.find_elements(*self.TABLE)) > 0

    def click_add_employee(self):
        """
        Clicks the 'Add Employee' button.
        """
        self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON)).click()

    def logout(self):
        """
        Clicks the logout link to end the session.
        """
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
