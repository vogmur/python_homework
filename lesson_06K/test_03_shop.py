import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_03_shop(driver):
    driver.get("https://www.saucedemo.com/")
    wait = WebDriverWait(driver, 10)

    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    )

    for button_id in (
        "add-to-cart-sauce-labs-backpack",
        "add-to-cart-sauce-labs-bolt-t-shirt",
        "add-to-cart-sauce-labs-onesie",
    ):
        driver.find_element(By.ID, button_id).click()

    driver.get("https://www.saucedemo.com/cart.html")

    wait.until(
        EC.visibility_of_element_located((By.ID, "checkout"))
    ).click()

    driver.find_element(By. ID, "first-name").send_keys("Иван")
    driver.find_element(By. ID, "last-name").send_keys("Петров")
    driver.find_element(By. ID, "postal-code").send_keys("123456")
    driver.find_element(By. ID, "continue").click()

    total = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, '[data-test="total-label"]')
        )
    )
    assert total.text.strip() == "Total: $58.29"
