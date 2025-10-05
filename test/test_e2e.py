from selenium import webdriver
from pages.login_page import LoginPage

driver = webdriver.Chrome()
login = LoginPage(driver)

login.open_homepage()
login.open_account_menu()
login.click_sign_in()

login.login_with_country_fix("201113611128", "5484434Mm*")

login.verify_homepage_opened()

driver.quit()
