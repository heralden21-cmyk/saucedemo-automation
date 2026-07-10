"""Session coverage — TC-012: logout ends the session and returns to login."""

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_logout(driver):
    login_page = LoginPage(driver).load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.is_loaded()

    inventory_page.logout()

    assert login_page.is_on_login_page()
