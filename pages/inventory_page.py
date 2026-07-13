from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    URL_PATH = "inventory.html"

    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self) -> bool:
        return self.URL_PATH in self.current_url() and self.is_visible(self.INVENTORY_LIST)

    def add_to_cart(self, item_id: str):
        """item_id matches saucedemo's data-test slug, e.g. 'sauce-labs-backpack'."""
        self.click((By.ID, f"add-to-cart-{item_id}"))

    def remove_from_cart(self, item_id: str):
        self.click((By.ID, f"remove-{item_id}"))

    def get_cart_count(self) -> int:
        return int(self.get_text(self.CART_BADGE)) if self.is_visible(self.CART_BADGE) else 0

    def go_to_cart(self):
        self.click_until(self.CART_LINK, lambda: "cart.html" in self.current_url())

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.wait_until_stable(self.LOGOUT_LINK)
        self.click_until(self.LOGOUT_LINK, lambda: "inventory.html" not in self.current_url())