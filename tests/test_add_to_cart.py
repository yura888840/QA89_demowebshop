import time

from pages.home_page import HomePage
from pages.product_page import ProductPage

def test_add_to_cart(driver):
    home_page = HomePage(driver)
    pdp = ProductPage(driver)

    home_page.click_first_featured_product()
    prev_qty = pdp.count_shopping_cart_qty()
    pdp.click_add_to_cart_btn()

    assert prev_qty == pdp.count_shopping_cart_qty() - 1
