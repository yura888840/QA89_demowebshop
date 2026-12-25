from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

class ProductPage(BasePage):
    PDP_URL = "https://demowebshop.tricentis.com/141-inch-laptop"
    PRODUCT_HEADER = (By.XPATH, "//h1[text()='14.1-inch Laptop']")
    NOTIFICATION_BAR = (By.ID, "bar-notification")
    ADD_TO_CART_BTN = (By.XPATH, "//*[@class='add-to-cart']")
    SHOPPING_CART_QTY = (By.XPATH, "//*[@id='topcartlink']/child::a/span[@class='cart-qty']")

    def open_product_page(self):
        self.driver.get(self.PDP_URL)

    def click_add_to_cart_btn(self):
        self.click(self.ADD_TO_CART_BTN)

        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.NOTIFICATION_BAR)
        )

    def get_cart_qty(self):
        counter = self.find(self.SHOPPING_CART_QTY).text.strip("()")

        return int(counter)

