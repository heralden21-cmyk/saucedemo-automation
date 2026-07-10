"""Cart coverage — TC-007: adding an item updates the cart badge to 1."""

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_item_to_cart(driver):
    login_page = LoginPage(driver).load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_to_cart("sauce-labs-backpack")

    assert inventory_page.get_cart_count() == 1
