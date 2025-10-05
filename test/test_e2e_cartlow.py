import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.homepage_page import HomePage
import time

@pytest.fixture(scope="class")
def setup(request):
    driver = webdriver.Chrome()
    driver.maximize_window()
    request.cls.driver = driver
    yield
    driver.quit()

@pytest.mark.usefixtures("setup")
class TestCartlowE2E:

    def test_e2e_shopping(self):
        driver = self.driver

       
        login = LoginPage(driver)
        home = HomePage(driver)

        login.open_homepage()
        login.open_account_menu()
        login.click_sign_in()

        egypt_phone = "201113611128"
        password = "5484434Mm*"

        login.login_with_country_fix(egypt_phone, password)
        assert login.verify_homepage_opened(), "Home page logo not detected after login"
        print(" Login successful")

        
        home.change_country_to_uae()

        home.search_and_add_item(
            "Dell Latitude 7490 Intel Core i7-8650U 14\" FHD Display, 16GB RAM, 512GB SSD, Windows 10 Pro",
            quantity=1
        )

       
        home.search_and_add_item(
            "Apple Watch Series 6 (40mm, GPS + Cellular) Gold Aluminum Case with Pink Sand Sport Band",
            quantity=2
        )

       
        home.open_cart_and_list_items()

        time.sleep(5)  
