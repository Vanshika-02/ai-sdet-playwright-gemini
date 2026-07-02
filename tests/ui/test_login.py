from pages.login_page import LoginPage


def test_valid_login(page):

    login = LoginPage(page)

    login.open()

    login.login(
        "Admin",
        "admin123"
    )

    page.wait_for_url("**/dashboard/**")

    assert "dashboard" in page.url.lower()