from ui.pages.employee_form_page import EmployeeFormPage
from ui.pages.employee_table_page import EmployeeTablePage
from ui.pages.delete_employee_modal import DeleteEmployeeModal


def test_ui_e01_refresh_during_edit(dashboard_page):
    """
    Ensures that refreshing the page while editing an employee does not break the UI
    and the user remains on the Employees Dashboard.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if the table is empty
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("Refresh")
        form.set_last_name("Edit")
        form.set_dependants(1)
        form.submit_add()
        table.wait_until_loaded()

    # Start editing and refresh the page
    table.click_first_row_edit()
    dashboard_page.driver.refresh()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_e05_delete_twice(dashboard_page):
    """
    Ensures that deleting an employee twice does not break the UI.
    The first delete should succeed, and the second should not cause UI errors.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    # Create a record if the table is empty
    if table.row_count() == 0:
        dashboard_page.click_add_employee()
        form = EmployeeFormPage(dashboard_page.driver)
        form.set_first_name("Double")
        form.set_last_name("Delete")
        form.set_dependants(1)
        form.submit_add()
        table.wait_until_loaded()

    # First delete
    table.click_first_row_delete()
    modal = DeleteEmployeeModal(dashboard_page.driver)
    modal.confirm()
    table.wait_until_loaded()

    # Second delete attempt (only if another row exists)
    if table.row_count() > 0:
        table.click_first_row_delete()
        modal = DeleteEmployeeModal(dashboard_page.driver)
        modal.confirm()
        table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title
