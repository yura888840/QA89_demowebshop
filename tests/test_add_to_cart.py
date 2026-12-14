import time

from pages.home_page import HomePage
from pages.product_page import ProductPage

def test_add_to_cart(driver):
    home_page = HomePage(driver)
    pdp = ProductPage(driver)

    home_page.click_first_featured_product()
    qty_before = pdp.get_cart_qty()
    pdp.click_add_to_cart_btn()

    assert qty_before == pdp.get_cart_qty() - 1

def test_remove_from_cart(driver):
    home_page = HomePage(driver)
    pdp = ProductPage(driver)

    home_page.click_first_featured_product()
    pdp.click_add_to_cart_btn()

    qty_before = pdp.get_cart_qty()

    # go to cart page
    # remove element
    # compare qty against qty_before