# Test Matrix – Paylocity Benefits API

This matrix covers all required scenarios to validate the API, including functional, negative, security, data integrity, and calculation tests.

---

## 1. Covered Endpoints

| Endpoint | Method | Description |
|---------|--------|-------------|
| `/api/Employees` | GET | Retrieve all employees |
| `/api/Employees` | POST | Create a new employee |
| `/api/Employees` | PUT | Update an existing employee |
| `/api/Employees/{id}` | GET | Retrieve employee by ID |
| `/api/Employees/{id}` | DELETE | Delete employee by ID |

---

## A. GET /api/Employees – Retrieve Employee List

| ID | Type | Scenario | Input | Expected Result |
|----|------|-----------|--------|------------------|
| GET-01 | Functional | Retrieve list when employees exist | N/A | 200 OK, list of Employee objects |
| GET-02 | Functional | Retrieve list when no employees exist | N/A | 200 OK, empty list |
| GET-03 | Security | Missing Authorization header | N/A | 401 Unauthorized |
| GET-04 | Security | Invalid token | Wrong header | 401 Unauthorized |
| GET-05 | Performance | Response under load | N/A | Response < 2s |
| GET-06 | Integrity | Validate readOnly fields | N/A | partitionKey, sortKey, gross, benefitsCost, net present and correct |

---

## B. POST /api/Employees – Create Employee

| ID | Type | Scenario | Body | Expected Result |
|----|------|-----------|------|------------------|
| POST-01 | Functional | Create valid employee | firstName, lastName, username | 200 OK |
| POST-02 | Validation | Missing required fields | Missing firstName | 400 Bad Request |
| POST-03 | Validation | Empty username | username: "" | 400 Bad Request |
| POST-04 | Validation | firstName > 50 chars | 51 chars | 400 Bad Request |
| POST-05 | Validation | lastName > 50 chars | 51 chars | 400 Bad Request |
| POST-06 | Validation | dependants < 0 | -1 | 400 Bad Request |
| POST-07 | Validation | dependants > 32 | 33 | 400 Bad Request |
| POST-08 | Validation | Negative salary | -2000 | 400 Bad Request |
| POST-09 | Validation | Manual id provided | id: "uuid" | Ignored or error |
| POST-10 | Security | Missing Authorization | N/A | 401 Unauthorized |
| POST-11 | Security | Invalid token | N/A | 401 Unauthorized |
| POST-12 | Integrity | Sending readOnly fields | gross, net, benefitsCost | API ignores them |
| POST-13 | Calculation | Validate benefits cost | dependants = 2 | benefitsCost = 1000 + (2×500) |
| POST-14 | Calculation | Validate net | salary = 2000 | net = salary - benefitsCost |
| POST-15 | Boundary | dependants = 0 | 0 | 200 OK |
| POST-16 | Boundary | dependants = 32 | 32 | 200 OK |
| POST-17 | Boundary | salary = 0 | 0 | Validate behavior |

---

## C. PUT /api/Employees – Update Employee

| ID | Type | Scenario | Body | Expected Result |
|----|------|-----------|------|------------------|
| PUT-01 | Functional | Update existing employee | valid id | 200 OK |
| PUT-02 | Functional | Update only one field | Change lastName | Field updated |
| PUT-03 | Validation | Non‑existent id | random uuid | 404 Not Found |
| PUT-04 | Validation | Missing required fields | Missing firstName | 400 Bad Request |
| PUT-05 | Validation | dependants out of range | 40 | 400 Bad Request |
| PUT-06 | Security | Missing Authorization | N/A | 401 Unauthorized |
| PUT-07 | Security | Invalid token | N/A | 401 Unauthorized |
| PUT-08 | Integrity | Attempt to modify readOnly fields | gross, net | API ignores them |
| PUT-09 | Calculation | Recalculate benefits | Change dependants | Updated benefitsCost |
| PUT-10 | Calculation | Recalculate net | Change salary | Updated net |
| PUT-11 | Boundary | firstName = 50 chars | 50 chars | 200 OK |
| PUT-12 | Boundary | firstName = 51 chars | 51 chars | 400 Bad Request |

---

## D. GET /api/Employees/{id} – Retrieve Employee by ID

| ID | Type | Scenario | Input | Expected Result |
|----|------|-----------|--------|------------------|
| GETID-01 | Functional | Retrieve existing employee | valid id | 200 OK |
| GETID-02 | Validation | Non‑existent id | random uuid | 404 Not Found |
| GETID-03 | Validation | Invalid id format | "123" | 400 Bad Request |
| GETID-04 | Security | Missing Authorization | N/A | 401 Unauthorized |
| GETID-05 | Security | Invalid token | N/A | 401 Unauthorized |

---

## E. DELETE /api/Employees/{id} – Delete Employee

| ID | Type | Scenario | Input | Expected Result |
|----|------|-----------|--------|------------------|
| DEL-01 | Functional | Delete existing employee | valid id | 200 OK |
| DEL-02 | Validation | Delete non‑existent employee | random uuid | 404 Not Found |
| DEL-03 | Validation | Invalid id format | "abc" | 400 Bad Request |
| DEL-04 | Security | Missing Authorization | N/A | 401 Unauthorized |
| DEL-05 | Security | Invalid token | N/A | 401 Unauthorized |
| DEL-06 | Integrity | Delete twice | already deleted id | 404 Not Found |

---

## F. Benefit Calculation Tests

| ID | Scenario | Input | Expected Result |
|----|-----------|--------|------------------|
| CALC-01 | Employee with no dependents | dependants = 0 | benefitsCost = 1000 |
| CALC-02 | Employee with 1 dependent | dependants = 1 | benefitsCost = 1500 |
| CALC-03 | Employee with 5 dependents | dependants = 5 | benefitsCost = 1000 + 5×500 |
| CALC-04 | Validate net | salary = 2000 | net = salary - benefitsCost |
| CALC-05 | Validate gross | salary = 2000 | gross = salary |

---

## G. Security Tests

| ID | Scenario | Expected Result |
|----|-----------|------------------|
| SEC-01 | Missing Authorization header | 401 Unauthorized |
| SEC-02 | Invalid token | 401 Unauthorized |
| SEC-03 | Incorrect token format | 401 Unauthorized |
| SEC-04 | Attempt to modify readOnly fields | API ignores changes |
| SEC-05 | JSON injection attempt | API rejects or sanitizes |

---

## H. Data Integrity Tests

| ID | Scenario | Expected Result |
|----|-----------|------------------|
| INT-01 | Create employee → retrieve employee | Data matches |
| INT-02 | Create → update → retrieve | Updated data returned |
| INT-03 | Create → delete → retrieve | 404 Not Found |
| INT-04 | Validate duplicate username behavior | Depends on implementation |

---
