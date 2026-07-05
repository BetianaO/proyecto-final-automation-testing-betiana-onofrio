from selenium.webdriver.common.by import By #permite seleccionar elementos dentro del DOM
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:

    ADD_TOO_CART = (By.ID, "add-to-cart-sauce-labs-backpack")
    ELIMINAR_PRODUCTO = (By.ID, "remove-sauce-labs-backpack") 
    CART_BOTON = (By.CLASS_NAME, "shopping_cart_link")
    CHECKOUT_BOTON = (By.ID, "checkout")
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUAR = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    COMPLETO = (By.CLASS_NAME, "complete-header")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def agregar_producto(self):
        self.driver.find_element(*self.ADD_TOO_CART).click()

    def ir_al_carrito(self):
        self.driver.find_element(*self.CART_BOTON).click()

    def iniciar_carrito(self):
        self.driver.find_element(*self.CHECKOUT_BOTON).click()

    def eliminar_producto(self):
        self.driver.find_element(*self.ELIMINAR_PRODUCTO).click()

    def completar_formulario(self, usuario): 
        
        self.wait.until(
            EC.presence_of_element_located(self.FIRST_NAME)
        ).send_keys(usuario["first_name"])

        self.wait.until(
            EC.presence_of_element_located(self.LAST_NAME)
        ).send_keys(usuario["last_name"])

        self.wait.until(
            EC.presence_of_element_located(self.POSTAL_CODE)
        ).send_keys(usuario["postal_code"])

    

    def continuar(self):

      boton_continuar = self.wait.until(
          EC.element_to_be_clickable((By.ID, "continue"))
      )
      boton_continuar.click()
      

      
    def finish(self):
        
       boton_finish = self.wait.until(
          EC.element_to_be_clickable((By.ID, "finish"))
        )
       
       boton_finish.click()
