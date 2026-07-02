import os
import pytest
from playwright.sync_api import sync_playwright

from ai.failure_explainer import explain_failure


@pytest.fixture
def page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            headless=False
        )

        page = browser.new_page()

        yield page

        # Run AI Failure Explainer only if the test failed
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:

            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)

            screenshot_path = os.path.join(
                screenshot_dir,
                f"{request.node.name}.png"
            )

            page.screenshot(path=screenshot_path)

            explain_failure(
            test_name=request.node.name,
            error_message=str(request.node.rep_call.longrepr),
            current_url=page.url,
            html=page.content()
        )

        browser.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    rep = outcome.get_result()

    setattr(item, "rep_" + rep.when, rep)