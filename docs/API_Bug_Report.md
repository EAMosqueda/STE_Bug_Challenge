# Paylocity Benefits API -- Bug Report

**Author:** Edgar Mosqueda

------------------------------------------------------------------------

# Overview

A full automated test suite (30 tests) was executed against the
Paylocity Benefits API.\
A total of **10 functional defects** were identified across validation,
authorization, data integrity, and benefits calculation logic.

This document provides detailed bug reports for each defect, including
reproduction steps, expected vs. actual results, and evidence.

------------------------------------------------------------------------

# Bug Summary Table

| ID | Title | Severity | Priority |
|----|--------|-----------|-----------|
| API-001 | Incorrect benefitsCost calculation | High | P1 |
| API-002 | PUT does not update employee data | High | P1 |
| API-003 | DELETE does not remove employee | High | P1 |
| API-004 | GET /Employees does not require Authorization | High | P1 |
| API-005 | POST allows negative salary | High | P1 |
| API-006 | PUT allows update without Authorization | High | P1 |
| API-007 | Incorrect validation for firstName length | Medium | P2 |
| API-008 | PUT does not recalculate benefitsCost/net | Medium | P2 |
| API-009 | PUT does not support partial updates | Medium | P2 |
| API-010 | GET /Employees/{id} returns data after DELETE | High | P1 |

------------------------------------------------------------------------

# API-001 -- Incorrect benefitsCost Calculation

**Severity:** High\
**Priority:** P1\
**Endpoint:** `POST /api/Employees`

### Description

The API returns an incorrect `benefitsCost` value.\
For 1 dependant, the expected cost is:

    1000 + (1 × 500) = 1500

### Steps to Reproduce

``` json
{
  "firstName": "Calc",
  "lastName": "One",
  "dependants": 1
}
```

### Expected Result

`benefitsCost = 1500`

### Actual Result

`benefitsCost != 1500`

### Evidence

Automated test failure: `test_calc_one_dependent`

------------------------------------------------------------------------

# API-002 -- PUT Does Not Update Employee Data

**Severity:** High\
**Priority:** P1\
**Endpoint:** `PUT /api/Employees`

### Steps to Reproduce

``` json
{
  "id": "<id>",
  "lastName": "Updated"
}
```

### Expected Result

`lastName` should be updated.

### Actual Result

`lastName` remains unchanged.

### Evidence

`test_integrity_create_update_retrieve`

------------------------------------------------------------------------

# API-003 -- DELETE Does Not Remove Employee

**Severity:** High\
**Priority:** P1\
**Endpoint:** `DELETE /api/Employees/{id}`

### Expected Result

`404 Not Found`

### Actual Result

`200 OK with employee data`

### Evidence

-   `test_integrity_create_delete_retrieve`
-   `test_delete_twice`

------------------------------------------------------------------------

# API-004 -- GET /Employees Does Not Require Authorization

**Severity:** High\
**Priority:** P1\
**Endpoint:** `GET /api/Employees`

### Expected Result

`401 Unauthorized`

### Actual Result

`200 OK`

### Evidence

`test_get_employees_no_auth`

------------------------------------------------------------------------

# API-005 -- POST Allows Negative Salary

**Severity:** High\
**Priority:** P1\
**Endpoint:** `POST /api/Employees`

### Steps to Reproduce

``` json
{
  "firstName": "John",
  "lastName": "Doe",
  "dependants": 1,
  "salary": -2000
}
```

### Expected Result

`400 Bad Request`

### Actual Result

`200 OK`

### Evidence

`test_post_negative_salary`

------------------------------------------------------------------------

# API-006 -- PUT Allows Update Without Authorization

**Severity:** High\
**Priority:** P1\
**Endpoint:** `PUT /api/Employees`

### Expected Result

`401 Unauthorized`

### Actual Result

`200 OK`

### Evidence

`test_put_no_auth`

------------------------------------------------------------------------

# API-007 -- Incorrect Validation for firstName Length

**Severity:** Medium\
**Priority:** P2\
**Endpoint:** `PUT /api/Employees`

### Steps to Reproduce

``` json
{
  "id": "<id>",
  "firstName": "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
}
```

### Expected Result

`200 OK`

### Actual Result

`400 Bad Request`

### Evidence

`test_put_firstname_50_chars`

------------------------------------------------------------------------

# API-008 -- PUT Does Not Recalculate benefitsCost or net

**Severity:** Medium\
**Priority:** P2\
**Endpoint:** `PUT /api/Employees`

### Expected Result

Updated `benefitsCost` and `net`

### Actual Result

Values remain unchanged

### Evidence

`test_put_recalculate_benefits`

------------------------------------------------------------------------

# API-009 -- PUT Does Not Support Partial Updates

**Severity:** Medium\
**Priority:** P2\
**Endpoint:** `PUT /api/Employees`

### Expected Result

`200 OK`

### Actual Result

`400 Bad Request`

### Evidence

`test_put_update_single_field`

------------------------------------------------------------------------

# API-010 -- GET /Employees/{id} Returns Data After DELETE

**Severity:** High\
**Priority:** P1\
**Endpoint:** `GET /api/Employees/{id}`

### Expected Result

`404 Not Found`

### Actual Result

`200 OK with employee data`

### Evidence

`test_integrity_create_delete_retrieve`
