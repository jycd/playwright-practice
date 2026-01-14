import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config import Config

def test_e2e_checkout_flow(page):
    # Initialize pages
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Login
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    assert inventory_page.get_url() == "https://www.saucedemo.com/inventory.html"

    # 2. Add item to cart
    item_name = "Sauce Labs Backpack"
    inventory_page.add_item_to_cart(item_name)
    assert inventory_page.get_cart_badge_count() == 1

    # 3. Go to cart
    inventory_page.go_to_cart()
    assert item_name in cart_page.get_item_names()

    # 4. Checkout
    cart_page.checkout()
    checkout_page.fill_information("John", "Doe", "12345")
    checkout_page.finish_checkout()

    # 5. Verify completion
    assert checkout_page.get_complete_message() == "Thank you for your order!"