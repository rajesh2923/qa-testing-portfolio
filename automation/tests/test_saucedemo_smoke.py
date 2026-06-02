import pytest

from automation.pages.login_page import LoginPage
from automation.pages.products_page import ProductsPage


BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"


@pytest.mark.ui
@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.open_url(BASE_URL)
    login_page.login(USERNAME, PASSWORD)

    assert products_page.is_products_page_visible(), "Products page is not visible after login"


@pytest.mark.ui
@pytest.mark.smoke
def test_products_are_displayed(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.open_url(BASE_URL)
    login_page.login(USERNAME, PASSWORD)

    assert products_page.get_inventory_count() == 6, "Expected 6 products on products page"


@pytest.mark.ui
@pytest.mark.regression
def test_add_product_to_cart(driver):
    login_page = LoginPage(driver)
    products_page = ProductsPage(driver)

    login_page.open_url(BASE_URL)
    login_page.login(USERNAME, PASSWORD)
    products_page.add_backpack_to_cart()

    assert products_page.get_cart_badge_count() == "1"


@pytest.mark.ui
@pytest.mark.regression
def test_locked_user_error(driver):
    login_page = LoginPage(driver)

    login_page.open_url(BASE_URL)
    login_page.login("locked_out_user", PASSWORD)

    assert "locked out" in login_page.get_error_message().lower()
