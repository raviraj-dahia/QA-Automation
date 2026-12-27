
from playwright.sync_api import expect


class CheckoutOverviewPage:

    def __init__(self, page):
        self.page = page

        self.page_title = page.locator(".title")
        self.cart_items = page.locator(".cart_item")
        self.product_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")

        self.subtotal = page.locator(".summary_subtotal_label")
        self.tax = page.locator(".summary_tax_label")
        self.total = page.locator(".summary_total_label")

        self.finish_button = page.locator("#finish")
        self.cancel_button = page.locator("#cancel")

    def verify_overview_page(self):
        expect(self.page_title).to_have_text("Checkout: Overview")

    def verify_item_count(self, expected_count):
        expect(self.cart_items).to_have_count(expected_count)

    def verify_product_in_overview(self, product_name):
        product = self.page.locator(".cart_item").filter(
            has_text=product_name
        )
        expect(product).to_be_visible()

    def get_amount(self, locator):
        text = locator.text_content()
        return float(text.split("$")[-1])

    def get_subtotal(self):
        return self.get_amount(self.subtotal)

    def get_tax(self):
        return self.get_amount(self.tax)

    def get_total(self):
        return self.get_amount(self.total)

    def verify_total_calculation(self):
        expected_total = round(
            self.get_subtotal() + self.get_tax(), 2
        )

        actual_total = self.get_total()

        assert actual_total == expected_total, (
            f"Expected total ${expected_total}, "
            f"but found ${actual_total}"
        )

    def finish_order(self):
        self.finish_button.click()
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/checkout-complete.html"
        )

    def cancel_order(self):
        self.cancel_button.click()
        expect(self.page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )
