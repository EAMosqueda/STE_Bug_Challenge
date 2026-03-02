import uuid


def test_put_update_single_field(client, create_employee):
    payload = {"id": create_employee, "lastName": "Updated"}
    response = client.update(payload)
    assert response.status_code == 200, "PUT-02: Expected 200 OK"


def test_put_dependants_out_of_range(client, create_employee):
    payload = {"id": create_employee, "firstName": "John", "lastName": "Doe", "dependants": 40}
    response = client.update(payload)
    assert response.status_code == 400, "PUT-05: Expected 400 Bad Request"


def test_put_no_auth(client, create_employee):
    payload = {"id": create_employee, "firstName": "John", "lastName": "Doe"}
    response = client.update(payload, headers={})
    assert response.status_code == 401, "PUT-06: Expected 401 Unauthorized"


def test_put_invalid_token(client, invalid_header, create_employee):
    payload = {"id": create_employee, "firstName": "John", "lastName": "Doe"}
    response = client.update(payload, headers=invalid_header)
    assert response.status_code == 401, "PUT-07: Expected 401 Unauthorized"


def test_put_recalculate_benefits(client, create_employee):
    payload = {"id": create_employee, "dependants": 5}
    response = client.update(payload)
    assert response.status_code == 200, "PUT-09: Expected 200 OK"


def test_put_firstname_50_chars(client, create_employee):
    payload = {"id": create_employee, "firstName": "A" * 50}
    response = client.update(payload)
    assert response.status_code == 200, "PUT-11: Expected 200 OK"


def test_put_firstname_51_chars(client, create_employee):
    payload = {"id": create_employee, "firstName": "A" * 51}
    response = client.update(payload)
    assert response.status_code == 400, "PUT-12: Expected 400 Bad Request"
