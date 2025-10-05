from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def open_homepage(self):
        self.driver.get("https://www.cartlow.com/intl/en")
        self.driver.maximize_window()
        print("Homepage opened")

    def open_account_menu(self):
        account_button = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(text(), 'Account')]")
        ))
        account_button.click()
        print("Opened account menu")

    def click_sign_in(self):
        sign_in_button = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(@href, 'login')]")
        ))
        sign_in_button.click()
        print("Clicked on Sign In")

    def enter_phone(self, number):
        phone_input = self.wait.until(EC.presence_of_element_located(
            (By.XPATH, "//input[@id='identifier']")
        ))
        phone_input.clear()
        phone_input.send_keys(number)
        print(f"Entered phone number: {number}")

    def click_continue(self):
        continue_button = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(., 'Continue')]")
        ))
        continue_button.click()
        print("Clicked Continue button")

    def change_country_to_egypt(self):
        print("Changing country to Egypt...")
        try:
            dropdown = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//div[contains(@class,'iti__selected-country-primary')]")
            ))
            dropdown.click()
            print("Opened country dropdown")
            time.sleep(1)
            egypt_option = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//span[contains(text(),'Egypt') or contains(text(),'+20')]")
            ))
            egypt_option.click()
            print("Selected Egypt 🇪🇬")
        except Exception as e:
            print("Could not change country:", e)

    def enter_password(self, password):
        try:
            password_input = self.wait.until(EC.presence_of_element_located(
                (By.XPATH, "//input[@type='password']")
            ))
            password_input.send_keys(password)
            print("Entered password")

            sign_in_button = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(., 'Sign In')]")
            ))
            sign_in_button.click()
            print("Clicked Sign In button")
        except Exception as e:
            print("Failed to enter password:", e)

    def login_with_country_fix(self, egypt_phone, password):
        self.enter_phone("501234567")
        self.click_continue()
        print("First attempt with default country code")
        time.sleep(2)

        self.change_country_to_egypt()
        self.enter_phone(egypt_phone)
        self.click_continue()
        print("Retried with Egypt phone number")
        time.sleep(2)
        self.enter_password(password)

    def verify_homepage_opened(self):
        try:
            home_logo = self.wait.until(EC.presence_of_element_located(
                (By.XPATH, "/html/body/div/header/div[1]/div/div[1]/div[1]/a/div[2]/img")
            ))
            if home_logo.is_displayed():
                print("Login successful")
                return True
        except:
            print("Home page not detected.")
            return False
