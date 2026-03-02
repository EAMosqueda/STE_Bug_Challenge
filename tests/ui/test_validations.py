from ui.pages.employee_form_page import EmployeeFormPage
from ui.pages.employee_table_page import EmployeeTablePage


def test_ui_v01_first_name_empty(dashboard_page):
    """
    Ensures that submitting the form with an empty firstName does not break the UI.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("")
    form.set_last_name("Last")
    form.set_dependants(1)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_v02_last_name_empty(dashboard_page):
    """
    Ensures that submitting the form with an empty lastName does not break the UI.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("First")
    form.set_last_name("")
    form.set_dependants(1)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_v03_first_name_too_long(dashboard_page):
    """
    Ensures that submitting a firstName longer than 50 characters does not break the UI.
    """
    long_name = "A" * 60

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name(long_name)
    form.set_last_name("Last")
    form.set_dependants(1)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_v04_negative_dependants(dashboard_page):
    """
    Ensures that submitting negative dependants does not break the UI.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Neg")
    form.set_last_name("Deps")
    form.set_dependants(-1)
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_v05_dependants_text(dashboard_page):
    """
    Ensures that submitting non-numeric dependants does not break the UI.
    """
    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Text")
    form.set_last_name("Deps")
    form.set_dependants("abc")
    form.submit_add()

    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()

    assert "Employees - Paylocity Benefits Dashboard" in dashboard_page.driver.title


def test_ui_v06_required_fields_block_submit(dashboard_page):
    """
    Ensures that required fields prevent submission and no new row is added.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()
    initial_count = table.row_count()

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("")
    form.set_last_name("")
    form.set_dependants("")
    form.submit_add()

    table.wait_until_loaded()

    assert table.row_count() == initial_count


def test_ui_v07_double_submit_no_duplicate(dashboard_page):
    """
    Ensures that double-clicking the submit button does not create duplicate entries.
    """
    table = EmployeeTablePage(dashboard_page.driver)
    table.wait_until_loaded()
    initial_count = table.row_count()

    dashboard_page.click_add_employee()
    form = EmployeeFormPage(dashboard_page.driver)
    form.set_first_name("Double")
    form.set_last_name("Click")
    form.set_dependants(1)
    form.submit_add()
    form.submit_add()  # second click should not duplicate

    table.wait_until_loaded()

    assert table.row_count() <= initial_count + 1
