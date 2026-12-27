
import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage


DATA_FILE = (
    Path(__file__).resolve().parents[1]
    / "test_data"
    / "login_data.json"
)

with open(DATA_FILE, "r", encoding="utf-8") as file:
    login_data = json.load(file)


@pytest.mark.parametrize("data", login_data)
def test_login(page, data):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(data["username"], data["password"])

    if data["expected"]:
        login_page.verify_login_success()
    else:
        login_page.verify_login_error(data["expected_message"])


def test_logout(page):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    login_page.verify_login_success()

    login_page.logout()
