from utils.driver_factory import get_driver
from utils.helpers import login
from selenium.webdriver.common.by import By

def test_catalogo_productos():

    driver = get_driver()

    login(driver)

    # Validar título página
    title = driver.title

    assert "Swag Labs" in title

    # Verificar productos visibles
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")

    assert len(productos) > 0

    # Obtener primer producto
    nombre = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_name"
    ).text

    precio = driver.find_element(
        By.CLASS_NAME,
        "inventory_item_price"
    ).text

    print(f"Producto: {nombre}")
    print(f"Precio: {precio}")

    driver.quit()