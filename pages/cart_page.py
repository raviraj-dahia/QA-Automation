
from playwright.sync_api import expect


class CartPage:

    def __init__(self, page):
        self.page = page

        self.page_title = page.locator(".title")
        self.cart_items = page.locator(".cart_item")
        self.cart_item_names = page.locator(".inventory_item_name")
        self.remove_buttons = page.locator(".cart_button")
        self.continue_shopping_button = page.locator("#continue-shopping")
        self.checkout_button = page.locator("#checkout")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def verify_cart_page(self):
        expect(self.page_title).to_have_text("Your Cart")

    def verify_item_count(self, expected_count):
        expect(self.cart_items).to_have_count(expected_count)

    def verify_product_in_cart(self, product_name):
        item = self.cart_items.filter(has_text=product_name)
        expect(item).to_have_count(1)

    def remove_product(self, product_name):
        item = self.cart_items.filter(has_text=product_name)
        expect(item).to_have_count(1)

        item.locator(".cart_button").click()

        expect(item).to_have_count(0)

    def verify_cart_is_empty(self):
        expect(self.cart_items).to_have_count(0)
        expect(self.cart_badge).to_have_count(0)

    def continue_shopping(self):
        self.continue_shopping_button.click()
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

    def proceed_to_checkout(self):
        self.checkout_button.click()
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/checkout-step-one.html"
        )
