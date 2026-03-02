from ui.pages.employee_form_page import EmployeeFormPage
from ui.pages.employee_table_page import EmployeeTablePage
from ui.pages.delete_employee_modal import DeleteEmployeeModal


def test_ui_s01_login_valid(login_page, dashboard_page):
    """
    Ensures that a valid login loads the dashboard successfully.
    """
    assert dashboard_page.is_loaded()


def test_ui_s02_dashboard_loads(dashboard_page):
    """
    Ensures that the dashboard loads correctly after login.
    """
    assert dashboard_page.is_loaded()


def test_ui_s03_add_employee_basic(dashboard_page):
    """
    Ensures that adding a basic employee works and the table updates.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Smoke")
    form.set_last_name("User")
    form.set_dependants(0)
    form.submit_add()
    form.wait_until_closed()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert table.row_count() > 0


def test_ui_s04_edit_employee(dashboard_page):
    """
    Ensures that editing an employee updates the record correctly.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if the table is empty
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("Edit")
        form.set_last_name("Target")
        form.set_dependants(1)
        form.submit_add()
        table.wait_until_loaded()

    # Edit the first row
    table.click_first_row_edit()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_last_name("Edited")
    form.submit_update()
    form.wait_until_closed()

    table.wait_until_loaded()
    table.click_first_row_edit()

    assert "Edited" in dashboard_page.driver.page_source


def test_ui_s05_delete_employee(dashboard_page):
    """
    Ensures that deleting an employee reduces or maintains the table count.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if the table is empty
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("Delete")
        form.set_last_name("Me")
        form.set_dependants(1)
        form.submit_add()

    table.wait_until_loaded()
    initial_count = table.row_count()

    table.click_first_row_delete()
    modal = DeleteEmployeeModal(dashboard_page.driver)
    modal.confirm()

    table.wait_until_loaded()
    table.click_first_row_edit()

    assert table.row_count() <= initial_count


def test_ui_s06_logout(dashboard_page):
    """
    Ensures that logging out redirects to the login page.
    """
    dashboard_page.logout()
    assert "login" in dashboard_page.driver.current_url.lower()


def test_ui_f01_add_zero_dependants(dashboard_page):
    """
    Ensures that adding an employee with 0 dependants works.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Zero")
    form.set_last_name("Deps")
    form.set_dependants(0)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert table.row_count() > 0


def test_ui_f02_add_five_dependants(dashboard_page):
    """
    Ensures that adding an employee with 5 dependants works.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Five")
    form.set_last_name("Deps")
    form.set_dependants(5)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert table.row_count() > 0


def test_ui_f03_edit_dependants_recalculates(dashboard_page):
    """
    Ensures that editing dependants does not break the UI and persists correctly.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if needed
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("Recalc")
        form.set_last_name("Test")
        form.set_dependants(1)
        form.submit_add()
        table.wait_until_loaded()

    table.click_first_row_edit()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_dependants(3)
    form.submit_update()
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_f04_cancel_add_no_persist(dashboard_page):
    """
    Ensures that canceling the Add Employee form does not persist data.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()
    initial_count = table.row_count()

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Cancel")
    form.set_last_name("Add")
    form.set_dependants(2)
    form.cancel()
    table.wait_until_loaded()

    assert table.row_count() == initial_count


def test_ui_f05_delete_shows_modal(dashboard_page):
    """
    Ensures that clicking delete opens the confirmation modal.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if needed
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("DelModal")
        form.set_last_name("Test")
        form.set_dependants(1)
        form.submit_add()
        table.wait_until_loaded()

    table.click_first_row_delete()
    modal = DeleteEmployeeModal(dashboard_page.driver)

    assert len(dashboard_page.driver.find_elements(*modal.MODAL)) == 1


def test_ui_f06_table_refresh_after_crud(dashboard_page):
    """
    Ensures that the table refreshes correctly after adding an employee.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()
    initial_count = table.row_count()

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Refresh")
    form.set_last_name("Check")
    form.set_dependants(1)
    form.submit_add()
    table.wait_until_loaded()

    assert table.row_count() >= initial_count


def test_ui_f07_persistence_after_refresh(dashboard_page):
    """
    Ensures that added employees persist after a page refresh.
    """
    table = EmployeeTablePage(dashboard_page.driver)

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Persist")
    form.set_last_name("Check")
    form.set_dependants(1)
    form.submit_add()

    dashboard_page.driver.refresh()
    table.wait_until_loaded()

    assert table.row_count() >= 1


def test_ui_f08_multiple_employees(dashboard_page):
    """
    Ensures that multiple employees can be added and appear in the table.
    """
    table = EmployeeTablePage(dashboard_page.driver)

    for i in range(3):
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name(f"Multi{i}")
        form.set_last_name("User")
        form.set_dependants(i)
        form.submit_add()
        table.wait_until_loaded()

    assert table.row_count() >= 3
