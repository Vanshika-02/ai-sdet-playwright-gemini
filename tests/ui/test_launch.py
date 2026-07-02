from playwright.sync_api import sync_playwright


def test_launch():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            headless=False
        )

        page = browser.new_page()
        page.goto("https://example.com")

        assert "Example" in page.title()

        browser.close()