from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from utils.helpers import  load_user_json
import pytest
from data.checkout_data import usuarios_checkout 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By 

usuario = load_user_json("data/user_correcto.json")


@pytest.mark.parametrize("username, password", usuario) 
def test_agregar_producto(driver, username, password):

    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.open()
    login_page.login(username, password)
    checkout_page.agregar_producto()

    numero = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")

    assert numero.is_displayed()

@pytest.mark.parametrize("username, password", usuario) 
def test_eliminar_producto(driver, username, password):

    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.open()
    login_page.login(username, password)
    checkout_page.agregar_producto()

    checkout_page.eliminar_producto()
    numero = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")   

    assert len(numero) == 0

@pytest.mark.parametrize("username, password", usuario) 
@pytest.mark.parametrize("checkout_data", usuarios_checkout)
def test_agregar_datos_checkout(driver, username, password, checkout_data):

    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.open()
    login_page.login(username, password)
    checkout_page.agregar_producto()
    checkout_page.ir_al_carrito()
    checkout_page.iniciar_carrito()
    checkout_page.completar_formulario(checkout_data) 
    checkout_page.continuar()

    assert driver.current_url == "https://www.saucedemo.com/checkout-step-two.html"



