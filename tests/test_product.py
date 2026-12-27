
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def open_products_page(page):
    login = LoginPage(page)
    login.open()
    login.login("standard_user", "secret_sauce")
    login.verify_login_success()

    return ProductPage(page)


def test_products_page_displays_six_products(page):
    products = open_products_page(page)

    products.verify_products_page()
    products.verify_product_count(6)


def test_product_names_are_visible(page):
    products = open_products_page(page)

    products.verify_product_names_are_visible()


def test_product_prices_are_visible(page):
    products = open_products_page(page)

    products.verify_product_prices_are_visible()


def test_sort_products_low_to_high(page):
    products = open_products_page(page)

    products.sort_products("lohi")

    prices = products.get_product_prices()

    assert prices == sorted(prices)


def test_sort_products_high_to_low(page):
    products = open_products_page(page)

    products.sort_products("hilo")

    prices = products.get_product_prices()

    assert prices == sorted(prices, reverse=True)


def test_sort_products_alphabetically(page):
    products = open_products_page(page)

    products.sort_products("az")

    names = products.product_names.all_text_contents()

    assert names == sorted(names)


def test_sort_products_reverse_alphabetically(page):
    products = open_products_page(page)

    products.sort_products("za")

    names = products.product_names.all_text_contents()

    assert names == sorted(names, reverse=True)


def test_open_product_details(page):
    products = open_products_page(page)

    products.open_product_details("Sauce Labs Backpack")

    assert page.locator(".inventory_details_name").inner_text() == (
        "Sauce Labs Backpack"
    )

    assert page.locator(".inventory_details_price").is_visible()
    assert page.locator(".inventory_details_img").is_visible()
