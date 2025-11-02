import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Config:
    BASE_URL = "https://localhost:2443"
    VALID_USERNAME = "root"
    VALID_PASSWORD = "0penBmc"
    INVALID_USERNAME = "wronguser"
    INVALID_PASSWORD = "wrongpass"

@pytest.fixture
def config():
    return Config()

@pytest.fixture
def driver():
    # Настройка драйвера
    options = webdriver.ChromeOptions()
    options.add_argument('--ignore-certificate-errors')
    options.add_argument('--ignore-ssl-errors')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1920,1080')
    
    # Используем webdriver-manager для автоматической загрузки драйвера
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)
    driver.set_page_load_timeout(30)
    
    yield driver
    
    # Закрытие браузера после тестов
    driver.quit()
