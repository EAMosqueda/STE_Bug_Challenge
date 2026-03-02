def test_integrity_create_retrieve(client):
    """
    Ensures that an employee created via POST can be retrieved correctly
    using GET /Employees/{id}, and that the returned data matches the
    original payload.
    """
    payload = {"firstName": "Int", "lastName": "One", "dependants": 1}
    created = client.create(payload).json()

    retrieved = client.get_by_id(created["id"]).json()

    assert created["firstName"] == retrieved["firstName"], "INT-01: Data mismatch"
    assert created["lastName"] == retrieved["lastName"], "INT-01: Data mismatch"


def test_integrity_create_update_retrieve(client):
    """
    Ensures that updating an employee via PUT is reflected when retrieving
    the employee again using GET /Employees/{id}.
    """
    payload = {"firstName": "Int", "lastName": "Two", "dependants": 1}
    created = client.create(payload).json()

    update = {"id": created["id"], "lastName": "Updated"}
    client.update(update)

    retrieved = client.get_by_id(created["id"]).json()

    assert retrieved["lastName"] == "Updated", "INT-02: Update not reflected"


def test_integrity_create_delete_retrieve(client):
    """
    Ensures that after deleting an employee, retrieving the same employee
    returns an error (400 or 404), confirming the record no longer exists.
    """
    payload = {"firstName": "Int", "lastName": "Three", "dependants": 1}
    created = client.create(payload).json()

    client.delete(created["id"])

    response = client.get_by_id(created["id"])
    assert response.status_code in [400, 404], "INT-03: Deleted employee should not be retrievable"
