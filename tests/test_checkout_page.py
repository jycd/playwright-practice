import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from config import Config

@pytest.fixture(scope="function")
def checkout_setup(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)
    
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.go_to_cart()
    cart_page.checkout()
    
    return checkout_page

def test_checkout_missing_information(checkout_setup):
    checkout_page = checkout_setup
    checkout_page.continue_button.click()
    assert "Error: First Name is required" in checkout_page.get_error_message()

def test_checkout_cancel(checkout_setup, page):
    checkout_page = checkout_setup
    # Cancel from Step 1
    page.locator("#cancel").click()
    assert page.url == f"{Config.BASE_URL}cart.html"

def test_checkout_overview_finish(checkout_setup, page):
    checkout_page = checkout_setup
    checkout_page.fill_information("John", "Doe", "12345")
    
    # Now on Step 2: Overview
    assert page.url == f"{Config.BASE_URL}checkout-step-two.html"
    
    # Verify item is present in overview (reusing cart item locator as it's similar structure usually,
    # but let's just check text on page for simplicity or use a locator if we had one)
    assert page.locator(".inventory_item_name").inner_text() == "Sauce Labs Backpack"
    
    checkout_page.finish_checkout()
    assert page.url == f"{Config.BASE_URL}checkout-complete.html"
    assert checkout_page.get_complete_message() == "Thank you for your order!"
    
    checkout_page.back_home_button.click()
    assert page.url == f"{Config.BASE_URL}inventory.html"