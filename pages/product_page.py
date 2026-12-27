
from playwright.sync_api import expect


class ProductPage:

    def __init__(self, page):
        self.page = page

        self.page_title = page.locator(".title")
        self.products = page.locator(".inventory_item")
        self.product_names = page.locator(".inventory_item_name")
        self.product_prices = page.locator(".inventory_item_price")
        self.add_remove_buttons = page.locator(".btn_inventory")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.sort_dropdown = page.locator(".product_sort_container")

    def verify_products_page(self):
        expect(self.page_title).to_have_text("Products")
        expect(self.products).to_have_count(6)

    def verify_product_count(self, expected_count):
        expect(self.products).to_have_count(expected_count)

    def verify_product_exists(self, product_name):
        product = self.products.filter(has_text=product_name)
        expect(product).to_have_count(1)

    def verify_product_names_are_visible(self):
        expect(self.product_names).to_have_count(6)

        for i in range(self.product_names.count()):
            expect(self.product_names.nth(i)).to_be_visible()

    def verify_product_prices_are_visible(self):
        expect(self.product_prices).to_have_count(6)

        for i in range(self.product_prices.count()):
            expect(self.product_prices.nth(i)).to_be_visible()

    def add_product_by_name(self, product_name):
        product = self.products.filter(has_text=product_name)
        expect(product).to_have_count(1)

        button = product.locator(".btn_inventory")
        expect(button).to_have_text("Add to cart")
        button.click()

        expect(button).to_have_text("Remove")

    def remove_product_by_name(self, product_name):
        product = self.products.filter(has_text=product_name)
        expect(product).to_have_count(1)

        button = product.locator(".btn_inventory")
        expect(button).to_have_text("Remove")
        button.click()

        expect(button).to_have_text("Add to cart")

    def add_multiple_products(self, product_names):
        for product_name in product_names:
            self.add_product_by_name(product_name)

        self.verify_cart_badge(len(product_names))

    def verify_cart_badge(self, expected_count):
        if expected_count == 0:
            expect(self.cart_badge).to_have_count(0)
        else:
            expect(self.cart_badge).to_have_text(str(expected_count))

    def sort_products(self, sort_option):
        self.sort_dropdown.select_option(sort_option)

    def get_product_prices(self):
        prices = self.product_prices.all_text_contents()

        return [
            float(price.replace("$", ""))
            for price in prices
        ]

    def open_product_details(self, product_name):
        product = self.products.filter(has_text=product_name)
        expect(product).to_have_count(1)

        product.locator(".inventory_item_name").click()

    def open_cart(self):
        self.cart_link.click()
