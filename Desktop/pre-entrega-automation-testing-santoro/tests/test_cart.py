from utils.driver_factory import get_driver
from utils.helpers import login
from selenium.webdriver.common.by import By

def test_agregar_producto_carrito():

    driver = get_driver()

    login(driver)

    # Agregar primer producto
    add_button = driver.find_element(
        By.CLASS_NAME,
        "btn_inventory"
    )

    add_button.click()

    # Validar contador carrito
    cart_badge = driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_badge"
    ).text

    assert cart_badge == "1"

    # Ir al carrito
    driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_link"
    ).click()

    # Validar producto en carrito
    producto = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_name"
    ).text

    assert producto != ""

    driver.quit()