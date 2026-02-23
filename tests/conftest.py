from playwright.sync_api import Playwright,Page,expect
import pytest
import os
from src.utils.config_loader import load_yaml

@pytest.fixture()
def setup_teardown(playwright : Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page: Page = context.new_page()
    page.goto('https://saucedemo.com')
    yield page
    context.close()
    browser.close()




@pytest.fixture(scope="session")
def users_data():
    return load_yaml("users.yml")  # share across fixtures

@pytest.fixture(scope="session")
def valid_username_credentials(users_data):
    username = users_data["login_users"]["standard"]["username"]
    password = os.getenv("SWAG_PASSWORD")
    if not password:
        raise RuntimeError("Environment variable SWAG_PASSWORD not set!")
    return {"username": username, "password": password}

@pytest.fixture
def invalid_username_credentials(users_data):
    """Returns invalid username + the same password (assuming app rejects by username)."""
    username = users_data["login_users"]["invalid"]["username"]
    password = os.getenv("SWAG_PASSWORD")  # still using the same known password
    if not password:
        raise RuntimeError("Environment variable SWAG_PASSWORD not set!")
    return {"username": username, "password": password}
