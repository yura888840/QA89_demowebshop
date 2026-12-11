from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common import TimeoutException

from selenium.webdriver.common.by import By

class LoginPage:
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "[href='/login']") # а это что за тип данных ?
    INPUT_EMAIL = (By.XPATH, '//input[@id="Email"]') # кортеж
    INPUT_PASSWORD = (By.XPATH, '//input[@id="Password"]')
    LOGIN_BUTTON = (By.XPATH, '//input[@value="Log in"]')
    LOGIN_ERRORS = (By.XPATH, '//div[@class="message-error"]') # упростить
    LOGOUT_NAV_LINK = (By.CSS_SELECTOR, '[href="/logout"]')

    def __init__(self, driver):
        self.driver = driver

    def open_login_page(self):
        self.driver.find_element(*self.LOGIN_NAV_LINK).click()

    def has_login_errors(self):
        msg_error = self.driver.find_element(*self.LOGIN_ERRORS)
        children = msg_error.find_elements(By.XPATH, "./*")

        return bool(children)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.LOGOUT_NAV_LINK)
            )

            return True
        except TimeoutException: return False


