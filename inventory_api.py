import sys
import json
from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from config import Config

def get_inventory_items(price_bucket):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        
        # Login
        login_page.navigate(Config.BASE_URL)
        login_page.login(Config.USERNAME, Config.PASSWORD)
        
        # Get items
        items = inventory_page.get_items_by_price_bucket(price_bucket)
            
        browser.close()
        return items

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python inventory_api.py <price_bucket>")
        print("Price buckets: low, medium, high")
        sys.exit(1)
        
    bucket = sys.argv[1]
    if bucket.lower() not in ["low", "medium", "high"]:
        print("Invalid price bucket. Choose from: low, medium, high")
        sys.exit(1)
        
    result = get_inventory_items(bucket)
    print(json.dumps(result, indent=2))