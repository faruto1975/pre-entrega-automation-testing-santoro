from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://www.saucedemo.com/"

def login(driver):

    driver.get(URL)

    wait = WebDriverWait(driver, 10)

    username = wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    )

    password = driver.find_element(By.ID, "password")

    username.send_keys("standard_user")
    password.send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    # Validar redirección
    wait.until(
        EC.url_contains("inventory.html")
    )