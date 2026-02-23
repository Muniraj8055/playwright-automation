import re
import pytest
from playwright.sync_api import Playwright, sync_playwright, expect
from src.pages.LoginPage import LoginPage


@pytest.mark.sanity
@pytest.mark.smoke
def test_login_with_valid_credentials(setup_teardown,valid_username_credentials) -> None:
    page = setup_teardown
    login_page = LoginPage(page)
    product_p = login_page.do_login(**valid_username_credentials)
    expect(product_p.product_header).to_be_visible()
    expect(product_p._products_header).to_have_text('Products')

@pytest.mark.sanity
@pytest.mark.smoke
def test_login_with_invalid_credentials(setup_teardown,invalid_username_credentials) -> None:
    page = setup_teardown
    login_page = LoginPage(page)
    login_page.do_login(**invalid_username_credentials,)
    expected_err_msg = 'Epic sadface: Username and password do not match any user in this service'
    actual_err_msg = login_page._err_msg_loc
    expect(actual_err_msg).to_have_text(expected_err_msg)

@pytest.mark.sanity
@pytest.mark.smoke
def test_login_with_no_credentials(setup_teardown) -> None:
    page = setup_teardown
    login_page = LoginPage(page)
    login_page.click_login_btn()
    expected_err_msg = 'Epic sadface: Username is required'
    actual_err_msg = login_page._err_msg_loc
    expect(actual_err_msg).to_have_text(expected_err_msg)

@pytest.mark.sanity
@pytest.mark.smoke
def test_access_inventory_without_login(setup_teardown):
    page = setup_teardown
    page.goto('https://www.saucedemo.com/inventory.html')
    login_page = LoginPage(page)
    expected_err_msg = "Epic sadface: You can only access '/inventory.html' when you are logged in."
    expect(login_page._err_msg_loc).to_contain_text(expected_err_msg)

