import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

options = Options()
options.add_argument("--window-size=1920,1080")
options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)


def snap(label):
    driver.save_screenshot(f"debug_{label}.png")
    print(f"[{label}] url={driver.current_url} title={driver.title!r}")


driver.get("https://www.saucedemo.com/")
snap("01_login_page")

driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
time.sleep(2)
snap("02_after_login")

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
time.sleep(1)
snap("03_after_add_to_cart")

driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
time.sleep(2)
snap("04_after_cart_click")

try:
    btn = driver.find_element(By.ID, "checkout")
    print("checkout button found. displayed:", btn.is_displayed(), "enabled:", btn.is_enabled(), "rect:", btn.rect)
except Exception as e:
    print("checkout button NOT found:", repr(e))

print("PAGE SOURCE LENGTH:", len(driver.page_source))
driver.quit()