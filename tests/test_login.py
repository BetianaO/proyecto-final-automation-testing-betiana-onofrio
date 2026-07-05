from pages.login_page import LoginPage
from utils.helpers import  load_user_json
import pytest 
from selenium.webdriver.common.by import By 

usuario_correcto = load_user_json("data/user_correcto.json")
usuario_incorrecto = load_user_json("data/user_incorrecto.json")


@pytest.mark.parametrize("username, password", usuario_correcto)
def test_login_correcto( driver, username, password ): 

    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"


@pytest.mark.parametrize("username, password", usuario_incorrecto)
def test_login_incorrecto( driver, username, password ): 

    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    mensaje = driver.find_element(By.CSS_SELECTOR, "h3[data-test='error']").text

    assert "Epic sadface: Username and password do not match any user in this service" in mensaje