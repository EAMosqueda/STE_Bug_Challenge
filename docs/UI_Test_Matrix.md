# Test Matrix – Paylocity Benefits UI

This matrix defines a **strategic** UI test set for the Benefits Dashboard, focusing on:
- High‑value smoke flows
- Core functional coverage (CRUD + calculations + integrity)
- Input validations and UX behavior
- Basic security and session handling
- Selected edge/stability scenarios

The goal is **not** to automate everything, but to cover **maximum risk with minimal, maintainable tests** (~20–25).

---

## 1. Covered UI Areas

| Area              | Description                               |
|-------------------|-------------------------------------------|
| Login             | Access control to the dashboard           |
| Dashboard         | Employees table, header, navigation       |
| Employee Modal    | Add / Edit employee form                  |
| Delete Modal      | Delete confirmation flow                  |
| Table Rendering   | Rows, “No employees found”, refresh       |
| Session & Security| Direct access, logout, expired session    |

---

## A. Smoke Tests – Business Blockers

> Run on every build / PR. Must always pass.

| ID      | Type   | Scenario                          | Precondition         | Expected Result                                      |
|---------|--------|-----------------------------------|----------------------|-----------------------------------------------------|
| UI-S01  | Smoke  | Valid login                       | Valid credentials    | User is redirected to Employees dashboard           |
| UI-S02  | Smoke  | Dashboard loads employees table   | Logged in            | `employeesTable` visible, page title is Employees   |
| UI-S03  | Smoke  | Add employee basic flow           | Logged in            | New employee appears in table                       |
| UI-S04  | Smoke  | Edit employee                     | At least 1 employee  | Last name updated and visible in table              |
| UI-S05  | Smoke  | Delete employee                   | At least 1 employee  | Employee removed or row count decreases / changes   |
| UI-S06  | Smoke  | Logout                            | Logged in            | User is redirected to Login page, session invalid   |

---

## B. Core Functional Regression

> Run nightly / CI. Covers main business flows and data integrity.

| ID      | Type        | Scenario                                   | Input / Action                                      | Expected Result                                      |
|---------|-------------|--------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|
| UI-F01  | Functional  | Add employee with 0 dependents             | firstName, lastName, dependants = 0                 | Employee created, row visible in table              |
| UI-F02  | Functional  | Add employee with 5 dependents             | firstName, lastName, dependants = 5                 | Employee created, row visible in table              |
| UI-F03  | Functional  | Edit dependents for existing employee      | Change dependants from N to M                       | Update succeeds, data persists after refresh        |
| UI-F04  | Functional  | Cancel Add does not persist                | Open modal, fill fields, click Cancel               | No new row added to table                           |
| UI-F05  | Functional  | Delete shows confirmation modal            | Click delete icon on first row                      | Delete modal appears with correct employee name     |
| UI-F06  | Integrity   | Table updates after Add                    | Add new employee                                    | Row count increases or new data visible             |
| UI-F07  | Integrity   | Persistence after browser refresh          | Add employee, refresh page                          | Employee still present in table                     |
| UI-F08  | Functional  | Multiple employees in table                | Create 3+ employees                                 | Table shows at least 3 rows                         |

*(Sorting is not implemented in the current UI, so it is intentionally excluded.)*

---

## C. Validation & UX Tests

> Demonstrate robust input handling and user experience.

| ID      | Type        | Scenario                                   | Input / Action                                      | Expected Result                                      |
|---------|-------------|--------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|
| UI-V01  | Validation  | Empty firstName                            | firstName = "", valid lastName, dependants = 1      | Employee not created, no new row                    |
| UI-V02  | Validation  | Empty lastName                             | lastName = "", valid firstName, dependants = 1      | Employee not created, no new row                    |
| UI-V03  | Validation  | firstName > 50 chars                       | firstName length > 50                               | Employee not created, no new row                    |
| UI-V04  | Validation  | Negative dependants                        | dependants = -1                                     | Employee not created, no new row / handled safely   |
| UI-V05  | Validation  | Non‑numeric dependants                     | dependants = "abc"                                  | Employee not created, no new row / handled safely   |
| UI-V06  | Validation  | All required fields empty                  | All fields empty, click Add                         | No new row added, user remains on dashboard         |
| UI-V07  | UX          | Double‑click Add does not duplicate        | Click Add twice quickly                             | At most one new row created                         |

*(Button disabled state while saving is not exposed in current UI, so it’s documented but not automated.)*

---

## D. Security & Session Tests

> Basic but critical checks often missed in UI automation.

| ID      | Type      | Scenario                                   | Input / Action                                      | Expected Result                                      |
|---------|-----------|--------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|
| UI-A01  | Security  | Direct access to /Benefits without login   | Open `/Prod/Benefits` in new browser session        | Redirected to Login page                            |
| UI-A02  | Security  | Session expired (simulated new session)    | New browser instance → open `/Prod/Benefits`        | Redirected to Login page                            |
| UI-A03  | Security  | Logout invalidates session                 | Login → Logout → navigate back to /Benefits         | Redirected to Login page / cannot access dashboard  |
| UI-A04  | Security  | Direct navigation to dashboard without token | Paste `/Prod/Benefits` URL after logout           | Redirected to Login page                            |

---

## E. Edge & Stability Scenarios

> Optional but high‑signal tests that show depth of thinking.

| ID      | Type        | Scenario                                   | Input / Action                                      | Expected Result                                      |
|---------|-------------|--------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|
| UI-E01  | Stability   | Refresh during edit                        | Open edit modal → refresh page                      | Page recovers, dashboard loads without error        |
| UI-E05  | Integrity   | Delete same employee twice                 | Delete employee → attempt delete again              | Second delete handled gracefully, UI remains stable |

*(Other edge cases like multi‑tab editing, slow network, 50+ employees are noted as future candidates but not automated for this challenge.)*

---

## 2. Automation Scope Summary

- **Total automated UI tests (target):** ~20–25
- **Included layers:**
  - Smoke: 6
  - Core Functional: 8
  - Validation & UX: 7
  - Security & Session: 4
  - Edge / Stability: 2 (at least 1–2 for differentiation)
- **Strategy:**
  - Prioritize **business‑critical flows** (login, CRUD, session)
  - Cover **high‑risk validations** and **data integrity**
  - Add **lightweight security and edge cases** to show senior‑level thinking
  - Avoid over‑automation of low‑value or unstable scenarios

---
