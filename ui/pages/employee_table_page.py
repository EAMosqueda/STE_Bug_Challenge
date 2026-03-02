from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class EmployeeTablePage:
    ROWS = (By.CSS_SELECTOR, "#employeesTable tbody tr")
    NO_DATA_CELL = (By.XPATH, "//td[contains(.,'No employees found')]")
    EDIT_ICON = (By.CSS_SELECTOR, "#employeesTable .fa-edit")
    DELETE_ICON = (By.CSS_SELECTOR, "#employeesTable .fa-times")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def row_count(self) -> int:
        """
        Returns the number of employee rows currently displayed in the table.
        """
        return len(self.driver.find_elements(*self.ROWS))

    def has_no_data_message(self) -> bool:
        """
        Returns True if the 'No employees found' message is displayed.
        """
        return len(self.driver.find_elements(*self.NO_DATA_CELL)) > 0

    def click_first_row_edit(self):
        """
        Clicks the edit icon on the first row of the table.
        """
        self.driver.find_elements(*self.EDIT_ICON)[0].click()

    def click_first_row_delete(self):
        """
        Clicks the delete icon on the first row of the table.
        """
        self.driver.find_elements(*self.DELETE_ICON)[0].click()

    def wait_until_loaded(self, timeout=10):
        """
        Waits until at least one row is present in the table.
        """
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.find_elements(*self.ROWS)) > 0
        )
