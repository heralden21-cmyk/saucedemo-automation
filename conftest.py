"""
Shared pytest fixtures.

pytest's idiomatic replacement for a JUnit-style "base test class" is a
fixture: every test that requests `driver` gets a fresh browser instance
(setup), and the `yield` splits it so teardown (driver.quit()) always runs
afterward, even if the test fails or raises.
"""

import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """On any failed test, log the page URL and save a screenshot so we can
    see exactly what was on screen at the moment of failure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        drv = item.funcargs.get("driver")
        if drv is not None:
            print(f"\nFailure URL: {drv.current_url}")
            print(f"Failure page title: {drv.title!r}")
            screenshots_dir = os.path.join(os.path.dirname(__file__), "reports", "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            path = os.path.join(screenshots_dir, f"{item.name}.png")
            drv.save_screenshot(path)
            print(f"Screenshot saved: {path}")


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-features=PasswordLeakDetection,PasswordManagerLeakWarning")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    # options.add_argument("--headless=new")  # uncomment to run without a visible browser window

    # Selenium Manager (bundled with Selenium 4.6+) resolves the matching
    # ChromeDriver automatically — no manual driver download/path needed.
    drv = webdriver.Chrome(options=options)

    yield drv

    drv.quit()
