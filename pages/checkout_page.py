from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_information(self, first_name: str, last_name: str, postal_code: str):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        self.click_until(
            self.CONTINUE_BUTTON,
            lambda: "checkout-step-two" in self.current_url() or self.is_visible(self.ERROR_MESSAGE),
        )

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE) if self.is_visible(self.ERROR_MESSAGE) else None

    def finish(self):
        self.click_until(self.FINISH_BUTTON, lambda: "checkout-complete" in self.current_url())

    def get_confirmation_message(self):
        return self.get_text(self.COMPLETE_HEADER) if self.is_visible(self.COMPLETE_HEADER) else None