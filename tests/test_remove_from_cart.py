from pages.cart_page import CartPage
from pages.components.page_header import PageHeader

def test_remove_from_cart(ensure_cart_has_test_product):
    page_header = PageHeader(ensure_cart_has_test_product)

    cart_qty_before = page_header.get_cart_qty()

    cart_page = CartPage(ensure_cart_has_test_product)
    cart_page.open_page()
    cart_page.remove_item()
    cart_page.click_update_cart_btn()

    cart_qty_after = page_header.get_cart_qty()
    assert cart_qty_before - 1 == cart_qty_after