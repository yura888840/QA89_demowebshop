from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.common import NoSuchElementException
from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class RegistrationPage(BasePage):
    REGISTER_NAV_LINK = (By.CSS_SELECTOR, "[href='/register']")
    REGISTER_PAGE_TITLE = (By.XPATH, "//h1[text()='Register']")
    LOGOUT_NAV_LINK = (By.CSS_SELECTOR, "[href='/logout']")
    PERSONAL_DATA_GENDER_SELECT_MALE = (By.CSS_SELECTOR, "#gender-male")
    PERSONAL_DATA_FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[id='FirstName']")
    PERSONAL_DATA_LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='LastName']")
    PERSONAL_DATA_EMAIL_INPUT = (By.ID, "Email")
    PASSWORD_INPUT = (By.ID, "Password")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "*[name='ConfirmPassword']")
    REGISTRATION_BTN = (By.ID, "register-button")

    def open_registration_page(self):
        self.click(self.REGISTER_NAV_LINK)

        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.REGISTER_PAGE_TITLE)
        )

    def select_male_gender(self):
        self.click(self.PERSONAL_DATA_GENDER_SELECT_MALE)

    def fill_first_name(self, first_name):
        self.fill(self.PERSONAL_DATA_FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name):
        self.fill(self.PERSONAL_DATA_LAST_NAME_INPUT, last_name)

    def fill_email(self, email):
        self.fill(self.PERSONAL_DATA_EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def fill_confirm_password(self, confirm_password):
        self.fill(self.CONFIRM_PASSWORD_INPUT, confirm_password)

    def is_registered(self):
        try:
            self.driver.find_element(*self.LOGOUT_NAV_LINK)
            return True
        except NoSuchElementException:
            return False



