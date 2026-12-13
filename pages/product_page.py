from selenium.webdriver.common.by import By

from pages.base_page import BasePage

class ProductPage(BasePage):
    ADD_TO_CART_BNT = (By.XPATH, "//*[@class='add-to-cart']")
    SHOPPING_CART_QTY_COUNT = (By.XPATH, "//*[@id='topcartlink']/child::a/span[@class='cart-qty']")

    def click_add_to_cart_btn(self):
        self.click(self.ADD_TO_CART_BNT)

    def count_shopping_cart_qty(self):
        counter = self.find(self.SHOPPING_CART_QTY_COUNT).text.strip("()")

        return int(counter)

