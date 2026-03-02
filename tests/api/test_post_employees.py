import uuid


def test_post_valid_employee(client):
    """
    Ensures that creating a valid employee returns 200 OK.
    """
    payload = {"firstName": "John", "lastName": "Doe", "dependants": 2}
    response = client.create(payload)
    assert response.status_code == 200, "POST-01: Expected 200 OK"


def test_post_missing_firstname(client):
    """
    Ensures that missing required field 'firstName' returns 400 Bad Request.
    """
    payload = {"lastName": "Doe", "dependants": 1}
    response = client.create(payload)
    assert response.status_code == 400, "POST-02: Expected 400 Bad Request"


def test_post_empty_firstname(client):
    """
    Ensures that an empty 'firstName' value returns 400 Bad Request.
    """
    payload = {"firstName": "", "lastName": "Doe", "dependants": 1}
    response = client.create(payload)
    assert response.status_code == 400, "POST-03: Expected 400 Bad Request"


def test_post_lastname_too_long(client):
    """
    Ensures that lastName exceeding the max length (50 chars) returns 400 Bad Request.
    """
    payload = {"firstName": "John", "lastName": "A" * 51, "dependants": 1}
    response = client.create(payload)
    assert response.status_code == 400, "POST-05: Expected 400 Bad Request"


def test_post_negative_salary(client):
    """
    Ensures that negative salary values are rejected with 400 Bad Request.
    """
    payload = {"firstName": "John", "lastName": "Doe", "dependants": 1, "salary": -2000}
    response = client.create(payload)
    assert response.status_code == 400, "POST-08: Expected 400 Bad Request"


def test_post_manual_id_provided(client):
    """
    Ensures that providing a manual ID is either ignored or rejected by the API.
    """
    payload = {
        "id": str(uuid.uuid4()),
        "firstName": "John",
        "lastName": "Doe",
        "dependants": 1
    }
    response = client.create(payload)
    assert response.status_code in [200, 400], "POST-09: API should ignore or reject manual ID"


def test_post_invalid_token(client, invalid_header):
    """
    Ensures that creating an employee with an invalid Authorization header
    returns 401 Unauthorized.
    """
    payload = {"firstName": "John", "lastName": "Doe", "dependants": 1}
    response = client.create(payload, headers=invalid_header)
    assert response.status_code == 401, "POST-11: Expected 401 Unauthorized"


def test_post_dependants_32(client):
    """
    Ensures that the API accepts dependants=32 (upper boundary test).
    """
    payload = {"firstName": "John", "lastName": "Doe", "dependants": 32}
    response = client.create(payload)
    assert response.status_code == 200, "POST-16: Expected 200 OK"


def test_post_salary_zero(client):
    """
    Ensures that salary=0 is handled consistently.
    Expected behavior may vary depending on API rules.
    """
    payload = {"firstName": "John", "lastName": "Doe", "dependants": 1, "salary": 0}
    response = client.create(payload)
    assert response.status_code in [200, 400], "POST-17: Behavior depends on API"
