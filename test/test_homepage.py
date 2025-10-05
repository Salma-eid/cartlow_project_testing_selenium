import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from pages.login_page import LoginPage
from pages.homepage_page import HomePage
import time
@pytest.mark.usefixtures("setup")
class TestHomePage:

    def test_homepage_after_login(self):
        login = LoginPage(self.driver)
        login.open_homepage()
        login.open_account_menu()
        login.click_sign_in()
        login.login_with_country_fix("201113611128", "5484434Mm*") 
        time.sleep(10)
       
        home = HomePage(self.driver)
        assert home.is_logo_displayed()
        print("Homepage logo is displayed")
