from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class EmployeeFormPage:
    MODAL = (By.ID, "employeeModal")

    ID_INPUT = (By.ID, "id")
    FIRST_NAME = (By.ID, "firstName")
    LAST_NAME = (By.ID, "lastName")
    DEPENDANTS = (By.ID, "dependants")

    ADD_BUTTON = (By.ID, "addEmployee")
    UPDATE_BUTTON = (By.ID, "updateEmployee")
    CANCEL_BUTTON = (By.CSS_SELECTOR, "#employeeModal button[data-dismiss='modal']")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def set_first_name(self, value):
        """
        Sets the first name field.
        """
        el = self.driver.find_element(*self.FIRST_NAME)
        el.clear()
        el.send_keys(value)

    def set_last_name(self, value):
        """
        Sets the last name field.
        """
        el = self.driver.find_element(*self.LAST_NAME)
        el.clear()
        el.send_keys(value)

    def set_dependants(self, value):
        """
        Sets the dependants field. Converts the value to string.
        """
        el = self.driver.find_element(*self.DEPENDANTS)
        el.clear()
        el.send_keys(str(value))

    def submit_add(self):
        """
        Clicks the Add button to submit a new employee.
        """
        self.driver.find_element(*self.ADD_BUTTON).click()

    def submit_update(self):
        """
        Clicks the Update button to submit changes to an existing employee.
        """
        self.driver.find_element(*self.UPDATE_BUTTON).click()

    def cancel(self):
        """
        Clicks the Cancel button to close the form without saving.
        """
        self.driver.find_element(*self.CANCEL_BUTTON).click()

    def wait_until_closed(self):
        """
        Waits until the employee modal is no longer visible.
        """
        WebDriverWait(self.driver, 10).until(
            EC.invisibility_of_element_located(self.MODAL)
        )
