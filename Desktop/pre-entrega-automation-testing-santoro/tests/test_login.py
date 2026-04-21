from utils.driver_factory import get_driver
from utils.helpers import login
from selenium.webdriver.common.by import By

def test_login_exitoso():

    driver = get_driver()

    login(driver)

    # Validar URL
    assert "inventory.html" in driver.current_url

    # Validar texto Swag Labs
    title = driver.find_element(By.CLASS_NAME, "app_logo").text

    assert "Swag Labs" in title

    driver.quit()