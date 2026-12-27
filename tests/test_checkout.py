
import json
from pathlib import Path

from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.checkout_overview_page import CheckoutOverviewPage


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "checkout_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    checkout_data = json.load(file)


def start_checkout(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    login.verify_login_success()

    products = ProductPage(page)
    products.add_product_by_name("Sauce Labs Backpack")
    products.open_cart()

    cart = CartPage(page)
    cart.proceed_to_checkout()

    return CheckoutPage(page)


def test_checkout_page_opens(page):
    checkout = start_checkout(page)

    checkout.verify_checkout_page()


def test_checkout_requires_first_name(page):
    checkout = start_checkout(page)

    checkout.submit_customer_details(
        "",
        "Kumar",
        "302001"
    )

    checkout.verify_validation_error(
        "Error: First Name is required"
    )


def test_checkout_requires_last_name(page):
    checkout = start_checkout(page)

    checkout.submit_customer_details(
        "Ravi",
        "",
        "302001"
    )

    checkout.verify_validation_error(
        "Error: Last Name is required"
    )


def test_checkout_requires_postal_code(page):
    checkout = start_checkout(page)

    checkout.submit_customer_details(
        "Ravi",
        "Kumar",
        ""
    )

    checkout.verify_validation_error(
        "Error: Postal Code is required"
    )


def test_checkout_with_valid_customer_details(page):
    checkout = start_checkout(page)

    checkout.submit_customer_details(
        checkout_data["first_name"],
        checkout_data["last_name"],
        checkout_data["postal_code"]
    )

    overview = CheckoutOverviewPage(page)
    overview.verify_overview_page()
    overview.verify_item_count(1)
    overview.verify_product_in_overview("Sauce Labs Backpack")


def test_cancel_checkout(page):
    checkout = start_checkout(page)

    checkout.cancel_checkout()

    cart = CartPage(page)
    cart.verify_cart_page()
    cart.verify_item_count(1)
