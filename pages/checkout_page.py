
from playwright.sync_api import expect


class CheckoutPage:

    def __init__(self, page):
        self.page = page

        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")

        self.continue_button = page.locator("#continue")
        self.cancel_button = page.locator("#cancel")
        self.error_message = page.locator("[data-test='error']")
        self.page_title = page.locator(".title")

    def verify_checkout_page(self):
        expect(self.page_title).to_have_text("Checkout: Your Information")

    def enter_customer_details(self, first_name, last_name, postal_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)

    def continue_checkout(self):
        self.continue_button.click()

    def submit_customer_details(
        self, first_name, last_name, postal_code
    ):
        self.enter_customer_details(
            first_name, last_name, postal_code
        )
        self.continue_checkout()

    def verify_validation_error(self, expected_message):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_have_text(expected_message)

    def cancel_checkout(self):
        self.cancel_button.click()
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/cart.html"
        )
