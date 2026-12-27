
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        browser_page = browser.new_page(
            viewport={"width": 1366, "height": 768}
        )

        yield browser_page

        browser.close()
