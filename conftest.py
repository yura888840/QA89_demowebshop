import pytest
from selenium import webdriver
from pages.product_page import ProductPage
from utils.logger_config import configure_logger
import logging
from pathlib import Path

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"

@pytest.fixture
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield driver

    logger.info(f"End driver")
    driver.quit()

@pytest.fixture
def ensure_cart_has_test_product(driver):
    pdp = ProductPage(driver)
    pdp.open_product_page()
    pdp.click_add_to_cart_btn()

    return driver