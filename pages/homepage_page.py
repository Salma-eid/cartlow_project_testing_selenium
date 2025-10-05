from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class HomePage:
    def __init__(self, driver):
        self.driver = driver

    
    def change_country_to_uae(self):
        try:
            country_menu = WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'UAE')]"))
            )
            country_menu.click()
            print("Country changed to UAE")
        except Exception as e:
            print(f" Could not change country: {e}")

    
    def search_and_add_item(self, product_name, quantity=1):
        wait = WebDriverWait(self.driver, 20)
        try:
            
            search_box = wait.until(
                EC.presence_of_element_located((By.NAME, "query"))
            )
            search_box.clear()
            search_box.send_keys(product_name)

            search_btn = wait.until(
                EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'cursor-pointer')]"))
            )
            search_btn.click()
            print(f" Searching for: {product_name}")

            
            first_product = wait.until(
                EC.element_to_be_clickable((By.XPATH, "(//div[contains(@class,'product-card')]//a)[1]"))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", first_product)
            first_product.click()
            print(" Opened first product page")

            
            add_to_cart = wait.until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div/main/div[2]/form/div/div/div[2]/div[6]/button"))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", add_to_cart)

            wait.until(lambda driver: add_to_cart.is_displayed() and add_to_cart.is_enabled())

            time.sleep(1)
            for _ in range(quantity):
                add_to_cart.click()
                print(f"Added {product_name} to cart")

            
            try:
                cart_count = wait.until(
                    EC.presence_of_element_located((By.XPATH, "/html/body/div/header/div[1]/div/div[1]/div[3]/div[2]/div[1]/span/span[2]"))
                )
                print(f"Cart updated, items: {cart_count.text}")
            except:
                print("Could not verify cart count update")

        except Exception as e:
            print(f"Could not add {product_name}: {e}")

    
    def open_cart_and_list_items(self):
        try:
            cart_btn = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div/header/div[1]/div/div[1]/div[3]/div[2]/div[1]/span"))
            )
            cart_btn.click()
            print(" Cart opened")
            time.sleep(2)

            
            cart_items = self.driver.find_elements(By.XPATH, "//div[contains(@class,'cart-item')]")
            if cart_items:
                print(" Cart contains:")
                for idx, item in enumerate(cart_items, 1):
                    try:
                        title = item.find_element(By.XPATH, ".//div[contains(@class,'title')]").text
                        qty = item.find_element(By.XPATH, ".//input").get_attribute("value")
                        print(f"   {idx}. {title} (x{qty})")
                    except:
                        print(f"   {idx}. [Item details not found]")
            else:
                print("Cart is empty!")

        except Exception as e:
            print(f" Could not open cart or list items: {e}")

   
    def remove_item_from_cart(self):
        try:
            remove_btn = WebDriverWait(self.driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, "/html/body/div/header/div[1]/div/div[1]/div[3]/div[2]/div[3]/div/div/div/div/div[2]/div/div/div[2]/span"))
            )
            remove_btn.click()
            print(" Item removed from cart")
            time.sleep(2)
        except Exception as e:
            print(f"Could not remove item: {e}")
