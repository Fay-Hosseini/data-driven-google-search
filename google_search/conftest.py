import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():

    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in headless mode
    chrome_options.add_argument("--disable-gpu")  # Recommended for headless
    chrome_options.add_argument("--window-size=1920,1080")  # Optional for consistent layout

    driver = webdriver.Chrome(service=Service(), options=chrome_options)
    driver.maximize_window()
    yield driver
    driver.quit()
