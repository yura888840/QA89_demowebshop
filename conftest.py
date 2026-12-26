import pytest
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from pages.product_page import ProductPage
from utils.logger_config import configure_logger
import logging
from pathlib import Path
from datetime import datetime
import re
from utils.selenium_listener import SeleniumEventListener

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"

@pytest.fixture(scope="function")
def driver():
    logger.info(f"Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield EventFiringWebDriver(driver, SeleniumEventListener())

    logger.info(f"End driver")
    driver.quit()

@pytest.fixture(scope="function")
def ensure_cart_has_test_product(driver):
    pdp = ProductPage(driver)
    pdp.open_product_page()
    pdp.click_add_to_cart_btn()

    return driver

@pytest.fixture(autouse=True, scope="function")
def save_screenshot_on_failure(request, driver):
    yield

    setup_report = getattr(request.node, "rep_setUp", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and call_report) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\?*"]', '_',request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"

    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info(f"Screenshot saved: %s", screenshot_path)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)