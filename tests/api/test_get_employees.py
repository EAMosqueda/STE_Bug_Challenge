def test_get_employees_success(client):
    """
    Ensures that the API returns a 200 OK response and a list of employees.
    """
    response = client.get_all()
    assert response.status_code == 200, "GET-01: Expected 200 OK"
    assert isinstance(response.json(), list), "GET-01: Expected list of employees"


def test_get_employees_empty_list(client):
    """
    Ensures that the API returns a list even when no employees exist.
    """
    response = client.get_all()
    assert response.status_code == 200, "GET-02: Expected 200 OK"
    assert isinstance(response.json(), list), "GET-02: Expected list even if empty"


def test_get_employees_no_auth(client):
    """
    Ensures that calling the endpoint without an Authorization header
    returns a 401 Unauthorized response.
    """
    response = client.get_all(headers={})
    assert response.status_code == 401, "GET-03: Expected 401 Unauthorized"


def test_get_employees_invalid_token(client, invalid_header):
    """
    Ensures that calling the endpoint with an invalid Authorization header
    returns a 401 Unauthorized response.
    """
    response = client.get_all(headers=invalid_header)
    assert response.status_code == 401, "GET-04: Expected 401 Unauthorized"


def test_get_employees_performance(client):
    """
    Ensures that the GET /Employees endpoint responds within an acceptable time.
    Expected response time: < 2 seconds.
    """
    import time  # kept local to avoid unused import warnings

    start = time.time()
    response = client.get_all()
    duration = time.time() - start

    assert response.status_code == 200, "GET-05: Expected 200 OK"
    assert duration < 2, f"GET-05: Expected response < 2s, got {duration}s"


def test_get_employees_readonly_fields(client):
    """
    Ensures that read-only fields (gross, benefitsCost, net) are present
    in the employee objects returned by the API.
    """
    response = client.get_all()
    assert response.status_code == 200, "GET-06: Expected 200 OK"

    if response.json():
        emp = response.json()[0]
        for field in ["gross", "benefitsCost", "net"]:
            assert field in emp, f"GET-06: Missing readOnly field '{field}'"
