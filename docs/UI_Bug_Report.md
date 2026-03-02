# Paylocity Benefits UI — Bug Report
**Author:** Edgar Mosqueda

---

## Overview
A full automated UI test suite (Smoke, Core, Validation, and Security), along with manual exploratory testing, was executed against the Paylocity Benefits Dashboard web application.

A total of **14 UI defects** were identified across validation, usability, modal behavior, data integrity, navigation, and security.

This document consolidates all defects found (automated + manual), and provides detailed bug reports for each issue, including reproduction steps, expected vs. actual results, and evidence.

---

## Bug Summary Table

| ID | Title | Severity | Priority |
|----|-----------------------------------------------|-----------|-----------|
| UI-001 | Missing Client-Side Validation for Required Fields | Medium | P2 |
| UI-002 | No Validation for Max Length | Medium | P2 |
| UI-003 | No Validation for Invalid Dependants | Medium | P2 |
| UI-004 | No Validation Feedback for Invalid Input | High | P1 |
| UI-005 | Name Fields Accept Invalid Characters | Medium | P2 |
| UI-006 | Submit Button Enabled with Invalid Input | Medium | P2 |
| UI-007 | Duplicate Employees Allowed | Medium | P2 |
| UI-008 | Double Submit Creates Duplicate Employees | High | P1 |
| UI-009 | Edit Modal Backdrop Remains | High | P1 |
| UI-010 | Browser Back Navigation Breaks UI | Medium | P2 |
| UI-011 | Unauthorized Access Allowed | Critical | P1 |
| UI-012 | Direct Dashboard Access Without Token | Critical | P1 |
| UI-013 | Missing Sorting Functionality | Low | P3 |
| UI-014 | Login with Invalid Username Causes HTTP 405 | High | P1 |

---

## UI-001 — Missing Client-Side Validation for Required Fields
**Severity:** Medium  
**Priority:** P2  
**Area:** Add Employee Modal  

### Description
The UI allows submitting the Add Employee form with empty firstName and lastName. The modal closes silently without feedback.

### Steps to Reproduce
- Open Dashboard  
- Click Add Employee  
- Leave required fields empty  
- Click Add  

### Expected Result
- Validation messages displayed  
- Submit button disabled  
- Modal remains open  

### Actual Result
- Modal closes  
- No error message  
- No employee created  

### Evidence
- test_ui_v01_first_name_empty  
- test_ui_v02_last_name_empty  

---

## UI-002 — No Validation for Max Length (firstName > 50 chars)
**Severity:** Medium  
**Priority:** P2  

### Description
The UI accepts names longer than 50 characters without warning.

### Steps to Reproduce
Enter a 60-character string in the firstName field and submit.

### Expected Result
Client-side validation should prevent overly long names.

### Actual Result
Modal closes, backend rejects silently, no feedback shown.

### Evidence
- test_ui_v03_first_name_too_long

---

## UI-003 — No Validation for Negative or Non-Numeric Dependants
**Severity:** Medium  
**Priority:** P2  

### Description
The UI allows negative values and text in the dependants field.

### Expected Result
- Numeric-only validation  
- No negative values allowed  

### Actual Result
Modal closes, backend rejects silently, no feedback.

### Evidence
- test_ui_v04_negative_dependants  
- test_ui_v05_dependants_text  

---

## UI-004 — No Validation Feedback for Invalid Input
**Severity:** High  
**Priority:** P1  

### Description
When invalid data is submitted, the UI provides no feedback. The modal closes and the user is returned to the dashboard without explanation.

### Expected Result
- Error message displayed  
- Modal remains open  
- Invalid fields highlighted  

### Actual Result
Silent failure with no feedback.

### Evidence
All validation tests V01–V05

---

## UI-005 — Name Fields Accept Invalid Characters
**Severity:** Medium  
**Priority:** P2  

### Description
The UI accepts numbers, symbols, emojis, and single-character names.

### Steps to Reproduce
Enter values like "123", "@@@", "😀", or "A" in name fields.

### Expected Result
Validation should restrict invalid characters and overly short names.

### Actual Result
Employee is created successfully.

### Evidence
Manual test: UI-05

---

## UI-006 — Submit Button Enabled with Invalid Input
**Severity:** Medium  
**Priority:** P2  

### Description
The Add button is always enabled, even when the form is invalid.

### Expected Result
Button should be disabled until all required fields are valid.

### Actual Result
Button remains enabled.

### Evidence
test_ui_v06_required_fields_block_submit

---

## UI-007 — Duplicate Employees Allowed
**Severity:** Medium  
**Priority:** P2  

### Description
The UI allows creating multiple employees with identical information.

### Expected Result
System should prevent duplicates or warn the user.

### Actual Result
Duplicate employees are created successfully.

### Evidence
Manual test: UI-01

---

## UI-008 — Double Submit Creates Duplicate Employees
**Severity:** High  
**Priority:** P1  

### Description
Rapid clicking of the Save button creates multiple duplicate employees.

### Expected Result
Button should be disabled after first click.

### Actual Result
Multiple duplicate records created.

### Evidence
- Manual test: UI-07  
- test_ui_v07_double_submit_no_duplicate  

---

## UI-009 — Edit Modal Does Not Close Properly (Backdrop Remains)
**Severity:** High  
**Priority:** P1  

### Description
After submitting an edit, the modal disappears but the backdrop remains (modal-backdrop show), blocking UI interaction and preventing table refresh.

### Expected Result
Modal closes fully and backdrop is removed.

### Actual Result
Backdrop remains and table does not refresh.

### Evidence
- test_ui_s04_edit_employee  
- Captured HTML includes: `<div class="modal-backdrop show"></div>`

---

## UI-010 — Browser Back Navigation Breaks UI
**Severity:** Medium  
**Priority:** P2  

### Description
Using the browser Back button after CRUD operations triggers a “Confirm Form Resubmission” warning and breaks the UI.

### Expected Result
UI should gracefully handle navigation.

### Actual Result
Browser shows resubmission warning and UI becomes unstable.

### Evidence
Manual test: UI-06

---

## UI-011 — Unauthorized Access Allowed (No Login Required)
**Severity:** Critical  
**Priority:** P1  

### Description
Protected pages can be accessed without authentication.

### Expected Result
Redirect to login page.

### Actual Result
Dashboard loads without login.

### Evidence
test_ui_a01_direct_access_without_login

---

## UI-012 — Direct Dashboard Access Without Token Allowed
**Severity:** Critical  
**Priority:** P1  

### Description
The dashboard loads even when no session token is present.

### Expected Result
User should be redirected to login.

### Actual Result
Dashboard loads normally.

### Evidence
test_ui_a04_direct_dashboard_without_token

---

## UI-013 — Missing Sorting Functionality in Employee Table
**Severity:** Low  
**Priority:** P3  

### Description
The employee table does not support sorting by any column.

### Expected Result
Columns should support sorting or indicate that sorting is unavailable.

### Actual Result
No sorting functionality present.

### Evidence
Manual test: UI-04

---

## UI-014 — Login with Invalid Username Causes HTTP 405 Crash
**Severity:** High  
**Priority:** P1  

### Description
Invalid login attempts cause an HTTP 405 error instead of a user-friendly message.

### Expected Result
Clear error message indicating invalid credentials.

### Actual Result
Application crashes with HTTP 405.

### Evidence
Manual test: UI-03

---

## Conclusion
The Paylocity Benefits UI exhibits significant issues in validation, security, data integrity, modal behavior, and usability.

These defects materially impact user experience, data quality, and system security.
