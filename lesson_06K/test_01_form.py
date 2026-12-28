import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture()
def driver():
    driver = webdriver.Edge()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_01_form(driver):
    driver.get(
        "https://bonigarcia.dev/"
        "selenium-webdriver-java/data-types.html"
    )
    wait = WebDriverWait(driver, 10)

    fields = {
        "first-name": "Иван",
        "last-name": "Петров",
        "address": "Ленина, 55-3",
        "e-mail": "test@skypro.com",
        "phone": "+7985899998787",
        "city": "Москва",
        "country": "Россия",
        "job-position": "QA",
        "company": "SkyPro",
    }

    for name, value in fields.items():
        driver.find_element(By.NAME, name).send_keys(value)

    driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]').click()

    zip_el = wait.until(EC.visibility_of_element_located((By.ID, "zip-code")))
    assert "alert-danger" in zip_el.get_attribute("class")

    for name in fields:
        el = wait.until(EC.visibility_of_element_located((By.ID, name)))
        assert "alert-success" in el.get_attribute("class")
