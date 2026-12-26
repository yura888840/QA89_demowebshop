from pages.login_page import LoginPage
import time

VALID_EMAIL = "manuel+100@gmail.com"
VALID_PASSWORD = "Manuel12345$"

UNREGISTERED_EMAIL = "manuelUnexisting@gmail.com"

INVALID_EMAIL = "manuel+100gmail.com"
INVALID_PASSWORD = "Manuel12345$"

def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()

    driver.find_element(*LoginPage.INPUT_EMAIL).send_keys(VALID_EMAIL)
    driver.find_element(*LoginPage.INPUT_PASSWORD).send_keys(VALID_PASSWORD)
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    assert login_page.is_logged_in()

def test_login_failed(driver):
    login_page = LoginPage(driver)

    login_page.open_login_page()

    driver.find_element(*LoginPage.INPUT_EMAIL).send_keys(UNREGISTERED_EMAIL)
    driver.find_element(*LoginPage.INPUT_PASSWORD).send_keys(VALID_PASSWORD)
    driver.find_element(*LoginPage.LOGIN_BUTTON).click()

    assert login_page.has_login_errors()

