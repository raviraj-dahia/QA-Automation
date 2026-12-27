
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage


def start_order(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    login.verify_login_success()

    products = ProductPage(page)

    products.add_multiple_products([
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ])

    products.open_cart()

    cart = CartPage(page)
    cart.verify_item_count(2)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(page)
    checkout.submit_customer_details(
        "Ravi",
        "Kumar",
        "302001"
    )

    overview = CheckoutOverviewPage(page)
    overview.verify_overview_page()

    return overview


def test_order_overview_contains_correct_products(page):
    overview = start_order(page)

    overview.verify_item_count(2)
    overview.verify_product_in_overview("Sauce Labs Backpack")
    overview.verify_product_in_overview("Sauce Labs Bike Light")


def test_order_subtotal_tax_and_total_calculation(page):
    overview = start_order(page)

    subtotal = overview.get_subtotal()
    tax = overview.get_tax()
    total = overview.get_total()

    assert subtotal > 0
    assert tax > 0
    assert total > subtotal

    overview.verify_total_calculation()


def test_finish_order_successfully(page):
    overview = start_order(page)

    overview.finish_order()

    success_message = page.locator(".complete-header")

    assert success_message.inner_text() == "Thank you for your order!"


def test_order_confirmation_description(page):
    overview = start_order(page)

    overview.finish_order()

    description = page.locator("[data-test='complete-text']")

    expect(description).to_be_visible()
    assert "dispatched" in description.inner_text().lower()


def test_back_home_after_order(page):
    overview = start_order(page)

    overview.finish_order()

    page.locator("#back-to-products").click()

    assert page.url == "https://www.saucedemo.com/inventory.html"

    ProductPage(page).verify_products_page()
