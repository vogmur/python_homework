from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_cookie_ayth():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 10)

    # 1. Открыть страницу GitFlic
    driver.get("https://gitflic.ru/")

    # 2. Установить cookie пользователя 1
    driver.add_cookie({
        "name": "SESSION",
        "value": "NGFkZjUzYmQtNGQxNy00ZTJhLWI4MGQtZjkzZTE4YmFlOGI3",
        "domain": "gitflic.ru"
    })
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"
    })

    # 3. Обновить страницу
    driver.refresh()

    # 4. Перейти на страницу пользователя 1
    driver.get("https://gitflic.ru/user/airsworld")
    wait.until(EC.url_contains("/user/airsworld"))

    # 5. Сохранить текущий URL
    url_user_1 = driver.current_url

    # 6. Разлогиниться (очистить куки)
    driver.delete_all_cookies()

    # 7. Установить cookie пользователя 2
    driver.add_cookie({
        "name": "SESSION",
        "value": "YWE5ZDQ0NjUtZTE1Zi00NGM0LWJjM2UtOWU0ZGU3YmU3YjAz",
        "domain": "gitflic.ru"
    })
    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"
    })

    # 8. Обновить страницу
    driver.refresh()

    # 9. Перейти на страницу пользователя 2
    driver.get("https://gitflic.ru/user/vogmur86")
    wait.until(EC.url_contains("/user/vogmur86"))

    # 10. Сохранить текущий URL
    url_user_2 = driver.current_url

    # 11. Провериить, что URL пользователей различаются
    assert url_user_1 != url_user_2

    driver.quit()
