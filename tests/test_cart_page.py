import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config import Config

@pytest.fixture(scope="function")
def cart_setup(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    
    # Add an item to have something in the cart
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.go_to_cart()
    
    return cart_page, inventory_page

def test_remove_item_from_cart(cart_setup):
    cart_page, _ = cart_setup
    item_name = "Sauce Labs Backpack"
    
    assert item_name in cart_page.get_item_names()
    cart_page.remove_item(item_name)
    assert item_name not in cart_page.get_item_names()

def test_continue_shopping(cart_setup, page):
    cart_page, _ = cart_setup
    cart_page.continue_shopping_button.click()
    assert page.url == f"{Config.BASE_URL}inventory.html"

def test_proceed_to_checkout(cart_setup, page):
    cart_page, _ = cart_setup
    cart_page.checkout()
    assert page.url == f"{Config.BASE_URL}checkout-step-one.html"