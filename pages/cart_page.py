from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

   
    def open_cart(self):
        cart_icon = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, "a.cart-icon")
        ))
        cart_icon.click()
        print("Cart opened")

   
    def remove_item(self, product_name):
        remove_button = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//h2[contains(text(),'{product_name}')]/following-sibling::button[contains(text(),'Remove')]")
        ))
        remove_button.click()
        print(f"Removed {product_name} from cart")

   
    def proceed_to_checkout(self):
        checkout_button = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(),'Checkout')]")
        ))
        checkout_button.click()
        print("Proceeded to checkout")
