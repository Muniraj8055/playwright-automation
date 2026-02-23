from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
from src.pages.LoginPage import LoginPage
from src.pages.ProductlistPage import ProductList

@pytest.mark.regression
@pytest.mark.sanity
def test_add_to_cart(setup_teardown,valid_username_credentials):
    page = setup_teardown
    product_page = ProductList(page)
    login_page = LoginPage(page)
    login_page.do_login(**valid_username_credentials)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.add_to_cart("Sauce Labs Bike Light")
    expect(product_page.product_count).to_have_text('2')


@pytest.mark.regression
@pytest.mark.sanity
def test_remove_from_cart(setup_teardown,valid_username_credentials):
    page = setup_teardown
    product_page = ProductList(page)
    login_page = LoginPage(page)
    login_page.do_login(**valid_username_credentials)
    product_page.add_to_cart("Sauce Labs Backpack")
    product_page.add_to_cart("Sauce Labs Bike Light")
    product_page.remove_from_cart("Sauce Labs Bike Light")
    expect(product_page.product_count).to_have_text('1')

    

