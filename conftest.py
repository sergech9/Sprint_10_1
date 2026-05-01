import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.home_page import HomePage
from pages.taxi_order_page import TaxiOrderPage


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def home_page(driver):
    page = HomePage(driver)
    page.open_home_page()
    return page


@pytest.fixture
def taxi_order_page(driver):
    return TaxiOrderPage(driver)
