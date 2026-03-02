# Paylocity STE Assessment – Bug Challenge

## Overview

This repository contains an automated test suite created for the **Paylocity Software Test Engineer (STE) Bug Challenge**.

The purpose of this project is to identify, document, and demonstrate defects in both the **API** and **UI** of the sample **Benefits Dashboard** application.  
The automation validates core employee‑management scenarios and exposes issues in validation, authorization, data integrity, and benefits calculations.

The test suite includes both **passing and intentionally failing tests** to clearly document existing defects.

## Tech Stack

- Python 3.9+
- Pytest – Test execution framework
- Selenium WebDriver – UI automation
- Requests – API automation
- WebDriver Manager – Automatic browser driver management
- Pytest-HTML – HTML test reporting

## Project Structure

```
paylocity-challenge/
│
├── config/
│   └── settings.py
│
├── api/
│   └── client/
│       └── employees_client.py
│
├── ui/
│   └── pages/
│       ├── login_page.py
│       ├── dashboard_page.py
│       ├── employee_form_page.py
│       ├── employee_table_page.py
│       ├── employee_modal_page.py
│       └── delete_employee_modal.py
│
├── tests/
│   │── api/
│   │   ├── conftest.py
│   │   ├── test_get_employees.py
│   │   ├── test_post_employees.py
│   │   ├── test_put_employees.py
│   │   ├── test_get_employee_by_id.py
│   │   ├── test_delete_employee.py
│   │   ├── test_calculations.py
│   │   └── test_integrity.py
│   │
│   └── ui/
│       ├── conftest.py
│       ├── test_edge_cases.py
│       ├── test_smoke_and_core.py
│       ├── test_validations.py
│       └── test_security.py
│
├── docs/
│   ├── API_Test_Matrix.md
│   ├── API_Bug_Report.md
│   ├── UI_Test_Matrix.md
│   └── UI_Bug_Report.md
│
├── requirements.txt
└── README.md
```
---

## Test Matrices (API & UI)

The project includes two detailed test matrices located in the `docs/` directory:

### **API_Test_Matrix.md**
This matrix documents:

- All API endpoints tested  
- Input variations and boundary values  
- Expected vs. actual behavior  
- Validation rules  
- Authorization scenarios  
- Data integrity and CRUD flows  
- Benefits calculation logic  

Each test case includes:

- Test ID  
- Description  
- Preconditions  
- Steps  
- Expected result  
- Actual result  
- Status (Pass / Fail)  
- Linked automated test (when applicable)

### **UI_Test_Matrix.md**
This matrix covers:

- Smoke tests  
- Core functional flows  
- Form validation rules  
- Edge cases (refresh, double submit, modal behavior)  
- Security scenarios (session expiration, direct navigation)  
- Cross‑browser considerations  
- Visual and usability checks  

The UI matrix maps directly to the automated Selenium tests in `tests/ui/`.

## Bug Reports (API & UI)

Two formal bug reports are included:

### **API_Bug_Report.md**
Documents defects such as:

- Missing validation on POST/PUT  
- Incorrect handling of negative or extreme values  
- Data mismatch between POST and GET  
- Incorrect or missing error codes  
- Benefits calculation inconsistencies  
- Authorization gaps  

### **UI_Bug_Report.md**
Documents UI‑specific issues such as:

- Missing client‑side validation  
- Modals not blocking background actions  
- Incorrect table refresh behavior  
- Session handling issues  
- Duplicate submissions  
- Inconsistent error messages  

---

## Prerequisites

- Python 3.9 or higher
- Google Chrome installed
- Internet connection (tests run against a live environment)

## Installation

Clone the repository:

```bash
git clone https://github.com/EAMosqueda/Paylocity-challenge.git
cd paylocity-challenge
```

Create and activate a virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Application URLs, credentials, and API authorization are configured in:

```
config/settings.py
```

This file includes:

- UI login URL
- Username and password
- API base URL
- Authorization token for API requests

No additional setup is required.

## Running the Tests

Run all tests (API + UI):

```bash
pytest
```

Run only API tests:

```bash
pytest tests/api/
```

Run only UI tests:

```bash
pytest tests/ui/
```

## Test Reports

After test execution, an HTML report is generated automatically:

```
report.html
```

Open this file in a browser to review:

- Test results
- Passed and failed tests
- Assertion messages describing detected defects

## Notes on Test Failures

Some tests are expected to fail.  
These failures represent real defects identified in the application, including:

- Duplicate employees being allowed
- Incorrect handling of dependant values (e.g., leading zeros)
- Missing validation and user feedback
- Data consistency issues between POST and GET API endpoints

Failing tests are intentionally designed to document these defects with clear assertion messages.

## Author

Edgar Mosqueda  
Software Test Engineer
