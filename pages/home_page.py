from time import sleep
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    FIRST_FEATURED_PRODUCT_PDP_LINK = (By.XPATH, "(//div[@class ='product-item'])[2]/child::div[@class='details']/h2/a")

    def click_first_featured_product(self):
        self.click(self.FIRST_FEATURED_PRODUCT_PDP_LINK)
        sleep(1)