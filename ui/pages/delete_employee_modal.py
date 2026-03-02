from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class DeleteEmployeeModal:
    MODAL = (By.ID, "deleteModal")
    CONFIRM_BUTTON = (By.ID, "deleteEmployee")
    CANCEL_BUTTON = (By.CSS_SELECTOR, "#deleteModal button[data-dismiss='modal']")
    DELETE_FIRST_NAME = (By.ID, "deleteFirstName")
    DELETE_LAST_NAME = (By.ID, "deleteLastName")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def confirm(self):
        """
        Clicks the confirmation button to delete the employee.
        """
        self.driver.find_element(*self.CONFIRM_BUTTON).click()

    def cancel(self):
        """
        Clicks the cancel button to close the modal without deleting.
        """
        self.driver.find_element(*self.CANCEL_BUTTON).click()

    def get_displayed_name(self) -> str:
        """
        Returns the full name displayed in the delete confirmation modal.
        """
        first = self.driver.find_element(*self.DELETE_FIRST_NAME).text
        last = self.driver.find_element(*self.DELETE_LAST_NAME).text
        return f"{first} {last}".strip()
