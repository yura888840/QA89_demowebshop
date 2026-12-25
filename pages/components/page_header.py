from selenium.webdriver.common.by import By

class PageHeader:
    SHOPPING_CART_QTY = (By.XPATH, "//*[@id='topcartlink']/child::a/span[@class='cart-qty']")

    def __init__(self, driver):
        self.driver = driver

    def get_cart_qty(self):
        counter = self.driver.find_element(*self.SHOPPING_CART_QTY).text.strip("()")

        return int(counter)