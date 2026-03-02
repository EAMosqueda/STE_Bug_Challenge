from config.settings import BASE_UI_URL


def test_ui_a01_direct_access_without_login(driver):
    """
    Ensures that navigating directly to /Benefits without a valid session
    redirects the user back to the login page.
    """
    driver.get(BASE_UI_URL.replace("/Account/Login", "/Benefits"))
    assert "login" in driver.title.lower() or "login" in driver.current_url.lower()


def test_ui_a02_session_expired(driver):
    """
    Simulates an expired session by using a fresh driver instance.
    Direct access to /Benefits should redirect to login.
    """
    driver.get(BASE_UI_URL.replace("/Account/Login", "/Benefits"))
    assert "login" in driver.title.lower() or "login" in driver.current_url.lower()


def test_ui_a03_logout_invalidates_session(dashboard_page):
    """
    Ensures that logging out invalidates the session.
    Reloading the page after logout should redirect to login.
    """
    dashboard_page.logout()
    dashboard_page.driver.get(dashboard_page.driver.current_url)
    assert "login" in dashboard_page.driver.current_url.lower()


def test_ui_a04_direct_dashboard_without_token(driver):
    """
    Ensures that navigating directly to /Benefits without authentication
    redirects the user to the login page.
    """
    driver.get("https://wmxrwq14uc.execute-api.us-east-1.amazonaws.com/Prod/Benefits")
    assert "login
