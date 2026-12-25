from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

class HomePage(BasePage):
    FIRST_FEATURED_PRODUCT_PDP_LINK = (By.XPATH, "(//div[@class ='product-item'])[2]/child::div[@class='details']/h2/a")

    def click_first_featured_product(self):
        self.click(self.FIRST_FEATURED_PRODUCT_PDP_LINK)

        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.LOGOUT_NAV_LINK)
        )