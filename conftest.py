import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from data.base_data import BASE_URL, WUNDOW_SIZE


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument(WUNDOW_SIZE)
    driver = webdriver.Chrome(options=options)
    driver.get(BASE_URL)
    yield driver
    driver.quit()