"""Checkout coverage — TC-010: end-to-end happy-path checkout."""

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_checkout_happy_path(driver):
    login_page = LoginPage(driver).load()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_to_cart("sauce-labs-backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    assert cart_page.is_loaded()
    cart_page.checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_information("Juan", "Dela Cruz", "1100")
    checkout_page.finish()

    assert checkout_page.get_confirmation_message() == "Thank you for your order!"
