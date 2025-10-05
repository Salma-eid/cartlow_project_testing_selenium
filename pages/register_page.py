from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class RegisterPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.cartlow.com/uae/en"

    def open_homepage(self):
        self.driver.get(self.url)
        self.driver.maximize_window()
        print(" Opened Cartlow homepage")

    def open_account_menu(self):
        
        try:
            wait = WebDriverWait(self.driver, 10)
            account_button = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Account')]")
            ))
            account_button.click()
            print("Opened Account dropdown")
            time.sleep(1)
        except Exception as e:
            print(f"Couldn't click Account button: {e}")

    def click_create_account(self):
       
        try:
            wait = WebDriverWait(self.driver, 10)
            create_button = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(., 'Create new account')]")
            ))
            create_button.click()
            print("Clicked on 'Create new account'")
        except Exception as e:
            print(f" Couldn't click Create New Account: {e}")

    def fill_phone_number(self, phone):
       
        try:
            wait = WebDriverWait(self.driver, 10)
            phone_input = wait.until(EC.presence_of_element_located((By.NAME, "phone")))
            phone_input.send_keys(phone)
            print("Filled phone number")
        except Exception as e:
            print(f"Couldn't fill phone number: {e}")
