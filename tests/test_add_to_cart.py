from pages.cart_page import CartPage
from pages.product_page import ProductPage
import logging

logger = logging.getLogger(__name__)

def test_add_to_cart(driver):
    pdp = ProductPage(driver)
    pdp.open_product_page()

    qty_before = pdp.get_cart_qty()
    pdp.click_add_to_cart_btn()
    logger.info(f"Adding to cart, new quantity : {pdp.get_cart_qty()}")
    assert qty_before == pdp.get_cart_qty() - 1

    cart_page = CartPage(driver)
    cart_page.open_page()
    assert cart_page.test_product_to_be_present_and_have_qty(1)
