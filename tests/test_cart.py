
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def open_products_page(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    login.verify_login_success()

    return ProductPage(page)


def test_add_one_product_to_cart(page):
    products = open_products_page(page)

    products.add_product_by_name("Sauce Labs Backpack")
    products.verify_cart_badge(1)

    products.open_cart()

    cart = CartPage(page)
    cart.verify_cart_page()
    cart.verify_item_count(1)
    cart.verify_product_in_cart("Sauce Labs Backpack")


def test_add_multiple_products_to_cart(page):
    products = open_products_page(page)

    product_names = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt"
    ]

    products.add_multiple_products(product_names)
    products.verify_cart_badge(3)

    products.open_cart()

    cart = CartPage(page)
    cart.verify_item_count(3)

    for product_name in product_names:
        cart.verify_product_in_cart(product_name)


def test_remove_one_product_from_cart(page):
    products = open_products_page(page)

    products.add_multiple_products([
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ])

    products.open_cart()

    cart = CartPage(page)
    cart.verify_item_count(2)

    cart.remove_product("Sauce Labs Backpack")

    cart.verify_item_count(1)
    cart.verify_product_in_cart("Sauce Labs Bike Light")


def test_remove_all_products_from_cart(page):
    products = open_products_page(page)

    products.add_multiple_products([
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ])

    products.open_cart()

    cart = CartPage(page)

    cart.remove_product("Sauce Labs Backpack")
    cart.remove_product("Sauce Labs Bike Light")

    cart.verify_cart_is_empty()


def test_continue_shopping(page):
    products = open_products_page(page)

    products.add_product_by_name("Sauce Labs Backpack")
    products.open_cart()

    cart = CartPage(page)
    cart.continue_shopping()

    products.verify_products_page()
    products.verify_cart_badge(1)


def test_remove_product_from_products_page(page):
    products = open_products_page(page)

    products.add_product_by_name("Sauce Labs Backpack")
    products.verify_cart_badge(1)

    products.remove_product_by_name("Sauce Labs Backpack")
    products.verify_cart_badge(0)
