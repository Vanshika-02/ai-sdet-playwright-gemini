from pages.login_page import LoginPage


def test_dashboard_loaded(page):

    login = LoginPage(page)

    login.open()

    login.login("Admin", "admin123")

    page.wait_for_url("**/dashboard/**")

    assert page.locator("h6").inner_text() == "Dashboard"