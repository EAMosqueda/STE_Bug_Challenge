import pytest
from api.client.employees_client import EmployeesClient
from config.settings import AUTH_HEADER


@pytest.fixture(scope="session")
def client():
    """
    Provides a shared EmployeesClient instance for all API tests.
    """
    return EmployeesClient()


@pytest.fixture
def invalid_header():
    """
    Returns an invalid Authorization header for negative testing.
    """
    return {"Authorization": "Basic INVALIDTOKEN"}


@pytest.fixture
def create_employee(client):
    """
    Creates a temporary employee for tests that require an existing record.
    Returns the employee ID.
    """
    payload = {
        "firstName": "Temp",
        "lastName": "User",
        "dependants": 1
    }

    response = client.create(payload)
    assert response.status_code == 200, f"Failed to create employee: {response.text}"

    return response.json()["id"]
