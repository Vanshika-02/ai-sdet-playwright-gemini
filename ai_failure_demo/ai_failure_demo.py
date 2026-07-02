"""
AI Failure Explainer Demonstration

This test intentionally fails to demonstrate the autonomous AI Failure
Explainer. On failure, the framework automatically:

- Captures failure details
- Collects execution context
- Invokes Gemini AI
- Generates a Markdown failure analysis report

This test is excluded from the standard regression suite.
"""

from pages.login_page import LoginPage


def test_invalid_login_demo(page):

    login = LoginPage(page)

    login.open()

    login.login(
        "Admin",
        "WrongPassword"
    )

    assert "dashboard" in page.url.lower()