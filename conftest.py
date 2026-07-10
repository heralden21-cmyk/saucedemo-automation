"""
Shared pytest fixtures.

pytest's idiomatic replacement for a JUnit-style "base test class" is a
fixture: every test that requests `driver` gets a fresh browser instance
(setup), and the `yield` splits it so teardown (driver.quit()) always runs
afterward, even if the test fails or raises.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless=new")  # uncomment to run without a visible browser window

    # Selenium Manager (bundled with Selenium 4.6+) resolves the matching
    # ChromeDriver automatically — no manual driver download/path needed.
    drv = webdriver.Chrome(options=options)

    yield drv

    drv.quit()
