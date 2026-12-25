from time import sleep

from selenium.common import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class CartPage(BasePage):
    PAGE_URL = "https://demowebshop.tricentis.com/cart"

    TEST_PRODUCT_QTY = (By.XPATH, "//a[@class='product-name' and text()='14.1-inch Laptop']/../../td[contains(@class, 'qty')]/input")
    REMOVE_FROM_CART_CHECKBOX = (By.NAME, "removefromcart")
    UPDATE_CART_BTN = (By.NAME, "updatecart")

    def open_page(self):
        self.driver.get(self.PAGE_URL)

    def test_product_to_be_present_and_have_qty(self, qty):
        try:
            value = self.find(self.TEST_PRODUCT_QTY).get_attribute("value")
            return int(value) == qty
        except TimeoutException: return False

    def remove_item(self):
        self.click(self.REMOVE_FROM_CART_CHECKBOX)

    def click_update_cart_btn(self):
        self.click(self.UPDATE_CART_BTN)


