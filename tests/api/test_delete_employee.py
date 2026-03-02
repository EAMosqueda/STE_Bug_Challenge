def test_delete_invalid_token(client, invalid_header, create_employee):
    """
    Ensures that deleting an employee with an invalid Authorization header
    returns a 401 Unauthorized response.
    """
    response = client.delete(create_employee, headers=invalid_header)
    assert response.status_code == 401, "DEL-05: Expected 401 Unauthorized"


def test_delete_twice(client, create_employee):
    """
    Validates delete behavior when attempting to delete the same employee twice.
    The first delete should succeed, while the second should return an error
    (either 400 Bad Request or 404 Not Found).
    """
    first = client.delete(create_employee)
    second = client.delete(create_employee)

    assert first.status_code == 200, "DEL-06: First delete should succeed"
    assert second.status_code in [400, 404], "DEL-06: Second delete should fail"
