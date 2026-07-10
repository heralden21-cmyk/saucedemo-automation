"""
Login coverage — TC-001 (valid), TC-002 (invalid password), TC-003 (locked-out),
written as ONE data-driven test instead of three separate test methods, per
Section 5.3's Data-Driven Testing task.
"""

import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

LOGIN_CASES = [
    pytest.param("standard_user", "secret_sauce", None, id="valid_login"),
    pytest.param(
        "standard_user",
        "wrong_password",
        "Epic sadface: Username and password do not match any user in this service",
        id="invalid_password",
    ),
    pytest.param(
        "locked_out_user",
        "secret_sauce",
        "Epic sadface: Sorry, this user has been locked out.",
        id="locked_out_user",
    ),
]


@pytest.mark.parametrize("username,password,expected_error", LOGIN_CASES)
def test_login(driver, username, password, expected_error):
    login_page = LoginPage(driver).load()
    login_page.login(username, password)

    if expected_error is None:
        inventory_page = InventoryPage(driver)
        assert inventory_page.is_loaded(), "Expected to land on the Products page after a valid login"
    else:
        assert login_page.get_error_message() == expected_error
