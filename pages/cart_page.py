from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    URL_PATH = "cart.html"

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def is_loaded(self) -> bool:
        return self.URL_PATH in self.current_url()

    def item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def checkout(self):
        self.click_until(self.CHECKOUT_BUTTON, lambda: "checkout-step-one" in self.current_url())