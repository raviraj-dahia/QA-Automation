
from playwright.sync_api import expect


class LoginPage:

    URL = "https://www.saucedemo.com/"

    def __init__(self, page):
        self.page = page

        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")
        self.page_title = page.locator(".title")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    def open(self):
        self.page.goto(self.URL)

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def verify_login_success(self):
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )
        expect(self.page_title).to_have_text("Products")

    def verify_login_error(self, expected_message):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_have_text(expected_message)

    def logout(self):
        self.menu_button.click()
        expect(self.logout_link).to_be_visible()
        self.logout_link.click()
        expect(self.login_button).to_be_visible()
