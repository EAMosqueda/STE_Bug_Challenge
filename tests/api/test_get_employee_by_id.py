def test_get_employee_invalid_token(client, invalid_header, create_employee):
    """
    Ensures that retrieving an employee with an invalid Authorization header
    returns a 401 Unauthorized response.
    """
    response = client.get_by_id(create_employee, headers=invalid_header)
    assert response.status_code == 401, "GETID-05: Expected 401 Unauthorized"