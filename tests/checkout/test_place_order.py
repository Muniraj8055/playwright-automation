import time
from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
from src.pages.CartPage import CartPage
from src.pages.CheckoutPage import CheckoutPage
from src.pages.LoginPage import LoginPage
from src.pages.ProductlistPage import ProductList

@pytest.mark.regression
@pytest.mark.sanity
def test_place_order(setup_teardown,valid_username_credentials):
    page = setup_teardown
    product_page = ProductList(page)
    login_page = LoginPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    login_page.do_login(**valid_username_credentials)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.add_to_cart("Sauce Labs Bike Light")
    expect(product_page.product_count).to_have_text('2')
    product_page.click_on_cart()
    cart_page.click_checkout()
    checkout_page.enter_details("Muni","raj","123")
    checkout_page.click_continue()
    checkout_page.click_finish()
    expect(checkout_page._confirm_msg).to_have_text("Thank you for your order!")

    
    
    
    