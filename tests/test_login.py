from pages.login_page import LoginPage
from pages.product_page import productPage
from playwright.sync_api import sync_playwright, expect
import pytest
import json


with open("login_data.json","r") as file:
    login_data = json.load(file)

        
@pytest.mark.parametrize("data",login_data)
def test_login(page,data):
    
    username = data["username"]
    password = data["password"]
    expected = data["expected"]
    expected_message = data["expected_message"]
    
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(username, password)
    product_page = productPage(page)

    if expected:
        login_page.verify_text(".title",expected_message=expected_message)
        # product_page.verify_product_name("Sauce Labs Backpack")
        # product_page.add_product_to_cart()
        product_page.add_product_by_name("Sauce Labs Backpack")
        # product_page.add_product_by_name("Sauce Labs Bike Light") 
        product_page.verify_cart_value("1")

    elif username == "" and password == "":
            login_page.verify_text("[data-test='error']",expected_message=expected_message)
            print("Login failed as expected for empty username and password")
                
    elif not expected:
        login_page.verify_text("[data-test='error']",expected_message=expected_message)
        print("Login failed as expected for user:", username)
    