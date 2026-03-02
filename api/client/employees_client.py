import requests
from config.settings import BASE_URL, AUTH_HEADER


class EmployeesClient:
    """
    Simple API client for interacting with the Paylocity Benefits API.
    Provides helper methods for all Employee-related endpoints.
    """

    def __init__(self, base_url=BASE_URL, headers=AUTH_HEADER):
        self.base_url = base_url
        self.headers = headers

    # ---------------------------------------------------------
    # GET /api/Employees
    # ---------------------------------------------------------
    def get_all(self, headers=None):
        """
        Retrieve all employees.
        """
        return requests.get(self.base_url, headers=headers or self.headers)

    # ---------------------------------------------------------
    # POST /api/Employees
    # ---------------------------------------------------------
    def create(self, payload, headers=None):
        """
        Create a new employee.
        """
        return requests.post(self.base_url, json=payload, headers=headers or self.headers)

    # ---------------------------------------------------------
    # PUT /api/Employees
    # ---------------------------------------------------------
    def update(self, payload, headers=None):
        """
        Update an existing employee.
        Full payload is required by the API.
        """
        return requests.put(self.base_url, json=payload, headers=headers or self.headers)

    # ---------------------------------------------------------
    # GET /api/Employees/{id}
    # ---------------------------------------------------------
    def get_by_id(self, emp_id, headers=None):
        """
        Retrieve a single employee by ID.
        """
        return requests.get(f"{self.base_url}/{emp_id}", headers=headers or self.headers)

    # ---------------------------------------------------------
    # DELETE /api/Employees/{id}
    # ---------------------------------------------------------
    def delete(self, emp_id, headers=None):
        """
        Delete an employee by ID.
        """
        return requests.delete(f"{self.base_url}/{emp_id}", headers=headers or self.headers)
