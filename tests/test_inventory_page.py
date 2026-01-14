import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from config import Config

@pytest.fixture(scope="function")
def inventory_page(page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    login_page.navigate(Config.BASE_URL)
    login_page.login(Config.USERNAME, Config.PASSWORD)
    return inventory_page

def test_sort_by_name_az(inventory_page):
    inventory_page.sort_by("az")
    items = inventory_page.inventory_items.all()
    names = [item.locator(".inventory_item_name").inner_text() for item in items]
    assert names == sorted(names)

def test_sort_by_name_za(inventory_page):
    inventory_page.sort_by("za")
    items = inventory_page.inventory_items.all()
    names = [item.locator(".inventory_item_name").inner_text() for item in items]
    assert names == sorted(names, reverse=True)

def test_sort_by_price_low_to_high(inventory_page):
    inventory_page.sort_by("lohi")
    items = inventory_page.inventory_items.all()
    prices = [float(item.locator(".inventory_item_price").inner_text().replace("$", "")) for item in items]
    assert prices == sorted(prices)

def test_sort_by_price_high_to_low(inventory_page):
    inventory_page.sort_by("hilo")
    items = inventory_page.inventory_items.all()
    prices = [float(item.locator(".inventory_item_price").inner_text().replace("$", "")) for item in items]
    assert prices == sorted(prices, reverse=True)

def test_filter_by_price_bucket_low(inventory_page):
    low_price_items = inventory_page.get_items_by_price_bucket("low")
    for item in low_price_items:
        assert item["price"] < 15

def test_filter_by_price_bucket_medium(inventory_page):
    medium_price_items = inventory_page.get_items_by_price_bucket("medium")
    for item in medium_price_items:
        assert 15 <= item["price"] <= 30

def test_filter_by_price_bucket_high(inventory_page):
    high_price_items = inventory_page.get_items_by_price_bucket("high")
    for item in high_price_items:
        assert item["price"] > 30

def test_inventory_item_details(inventory_page):
    # Verify details of the first item (Sauce Labs Backpack by default)
    first_item = inventory_page.inventory_items.first
    name = first_item.locator(".inventory_item_name").inner_text()
    desc = first_item.locator(".inventory_item_desc").inner_text()
    price = first_item.locator(".inventory_item_price").inner_text()
    
    assert name == "Sauce Labs Backpack"
    assert "carry.allTheThings() with the sleek, streamlined Sly Pack" in desc
    assert price == "$29.99"

def test_add_remove_item_inventory(inventory_page, page):
    cart_page = CartPage(page)

    # 2. Add item to cart
    item_name = "Sauce Labs Backpack"
    inventory_page.add_item_to_cart(item_name)
    assert inventory_page.get_cart_badge_count() == 1

    # 3. Remove item from inventory page
    inventory_page.remove_item(item_name)
    assert inventory_page.get_cart_badge_count() == 0

    # 4. Go to cart and verify empty
    inventory_page.go_to_cart()
    assert item_name not in cart_page.get_item_names()