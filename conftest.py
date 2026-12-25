import pytest
from selenium import webdriver
from pages.product_page import ProductPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver

    driver.quit()

@pytest.fixture
def ensure_cart_has_test_product(driver):
    pdp = ProductPage(driver)
    pdp.open_product_page()
    pdp.click_add_to_cart_btn()

    return driver