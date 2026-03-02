def test_calc_one_dependent(client):
    """
    Validates that benefitsCost is correctly calculated for an employee
    with exactly one dependant.
    Expected formula:
        baseCost = 1000
        dependantCost = 500 * dependants
    """
    payload = {"firstName": "Calc", "lastName": "One", "dependants": 1}
    response = client.create(payload)
    data = response.json()

    assert data["benefitsCost"] == 1500, "CALC-02: Expected benefitsCost=1500"


def test_calc_gross(client):
    """
    Validates that the gross salary value returned by the API is correct.
    Expected gross = 2000 (fixed value defined by the system).
    """
    payload = {"firstName": "Calc", "lastName": "Gross", "dependants": 1}
    response = client.create(payload)
    data = response.json()

    assert data["gross"] == 2000, "CALC-05: Expected gross=2000"
