"""
Base Page Object.

Every page object in this project inherits from BasePage. It centralizes
explicit waits and low-level Selenium interactions so that:
  - Individual page objects stay short and readable (just locators + actions).
  - Test files never touch Selenium's `By`/`WebDriverWait` APIs directly.
"""

import os
import time

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

DEFAULT_TIMEOUT = 20

# Optional pacing for demos: set the SLOW_MO env var (seconds) to add a
# small pause after every click/type action, so a human watching the
# browser can actually follow along. Leave unset (0) for normal fast runs.
SLOW_MO = float(os.environ.get("SLOW_MO", "0"))


class BasePage:
    def __init__(self, driver, timeout: int = DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        element = self.find(locator)
        try:
            element.click()
        except StaleElementReferenceException:
            self.find(locator).click()
        if SLOW_MO:
            time.sleep(SLOW_MO)

    def type_text(self, locator, text: str):
        field = self.find(locator)
        field.clear()
        field.send_keys(text)
        if SLOW_MO:
            time.sleep(SLOW_MO)

    def get_text(self, locator) -> str:
        return self.find(locator).text

    def is_visible(self, locator) -> bool:
        try:
            return self.find(locator).is_displayed()
        except Exception:
            return False

    def current_url(self) -> str:
        return self.driver.current_url

    def wait_until_stable(self, locator, checks: int = 3, interval: float = 0.1):
        last_rect = None
        stable_count = 0
        end_time = time.monotonic() + self.wait._timeout
        while time.monotonic() < end_time:
            el = self.find(locator)
            rect = (el.rect["x"], el.rect["y"])
            if rect == last_rect:
                stable_count += 1
                if stable_count >= checks:
                    return el
            else:
                stable_count = 0
            last_rect = rect
            time.sleep(interval)
        return self.find(locator)

    def click_until(self, locator, success_check, attempts: int = 3, per_attempt_timeout: float = 5):
        last_error = None
        for _ in range(attempts):
            try:
                self.click(locator)
            except Exception as exc:
                last_error = exc
                continue
            end = time.monotonic() + per_attempt_timeout
            while time.monotonic() < end:
                try:
                    if success_check():
                        return
                except Exception as exc:
                    last_error = exc
                time.sleep(0.2)
        raise TimeoutError(
            f"click_until: success_check never became true after {attempts} attempts"
        ) from last_error