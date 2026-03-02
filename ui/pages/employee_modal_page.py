from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class EmployeeModalPage:
    MODAL = (By.CSS_SELECTOR, ".modal-dialog")
    CLOSE_BUTTON = (By.CSS_SELECTOR, ".modal-header button, .modal-footer button.close")
    EDIT_BUTTON = (By.XPATH, "//button[contains(.,'Edit')]")
    DELETE_BUTTON = (By.XPATH, "//button[contains(.,'Delete')]")

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def is_open(self) -> bool:
        """
        Returns True if the employee modal dialog is currently visible.
        """
        return len(self.driver.find_elements(*self.MODAL)) > 0

    def close(self):
        """
        Clicks the modal close button.
        """
        self.driver.find_element(*self.CLOSE_BUTTON).click()

    def click_edit(self):
        """
        Clicks the Edit button inside the modal.
        """
        self.driver.find_element(*self.EDIT_BUTTON).click()

    def click_delete(self):
        """
        Clicks the Delete button inside the modal.
        """
        self.driver.find_element(*self.DELETE_BUTTON).click()
