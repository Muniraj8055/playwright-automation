from playwright.sync_api import Playwright, sync_playwright, expect
import pytest
from src.pages.LoginPage import LoginPage
from src.pages.ProductlistPage import ProductList

@pytest.mark.regression
@pytest.mark.smoke
def test_logout(setup_teardown,valid_username_credentials) -> None:
    page = setup_teardown
    login_page = LoginPage(page)
    login_page.do_login(**valid_username_credentials)

    product_list_page = ProductList(page)
    
    expect(page.get_by_text("Swag Labs")).to_be_visible()
    product_list_page.click_hamburger()
    product_list_page.click_logout()
    expect(login_page._login_btn).to_be_visible()