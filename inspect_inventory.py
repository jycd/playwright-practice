from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from config import Config

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        login_page = LoginPage(page)
        
        # Login
        login_page.navigate(Config.BASE_URL)
        login_page.login(Config.USERNAME, Config.PASSWORD)
        
        # Wait for inventory items
        page.wait_for_selector(".inventory_item")
        
        # Get the first item's HTML
        first_item = page.locator(".inventory_item").first
        print(first_item.inner_html())
        
        browser.close()

if __name__ == "__main__":
    run()