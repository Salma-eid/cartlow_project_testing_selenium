import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="class")
def setup(request):
    
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")  
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-extensions")

   
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=chrome_options)
    
    driver.implicitly_wait(10)  
    request.cls.driver = driver

    yield driver
    driver.quit()
