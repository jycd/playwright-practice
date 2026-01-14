from playwright.sync_api import Page
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.inventory_items = page.locator("[data-test='inventory-item']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")

    def add_item_to_cart(self, item_name: str):
        # Find the item by text and click the "Add to cart" button within that item's container
        # Convert item name to data-test format (lowercase, spaces to hyphens)
        item_slug = item_name.lower().replace(" ", "-")
        self.page.locator(f"[data-test='add-to-cart-{item_slug}']").click()

    def remove_item(self, item_name: str):
        # Find the item by text and click the "Remove" button within that item's container
        # Convert item name to data-test format (lowercase, spaces to hyphens)
        item_slug = item_name.lower().replace(" ", "-")
        self.page.locator(f"[data-test='remove-{item_slug}']").click()

    def get_cart_badge_count(self) -> int:
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def go_to_cart(self):
        self.cart_link.click()
    
    def sort_by(self, option: str):
        """
        Options: 'az' (Name (A to Z)), 'za' (Name (Z to A)), 'lohi' (Price (low to high)), 'hilo' (Price (high to low))
        """
        self.sort_dropdown.select_option(option)

    def get_items_by_price_bucket(self, price_bucket: str) -> list:
        """
        Retrieves inventory items filtered by price bucket.
        Price buckets: 'low' (< $15), 'medium' ($15 - $30), 'high' (> $30)
        Returns a list of dictionaries containing item name, description, and price.
        """
        items = []
        inventory_items = self.inventory_items.all()
        
        for item in inventory_items:
            name = item.locator("[data-test='inventory-item-name']").inner_text()
            description = item.locator("[data-test='inventory-item-desc']").inner_text()
            price_text = item.locator("[data-test='inventory-item-price']").inner_text()
            price = float(price_text.replace("$", ""))
            
            item_data = {
                "name": name,
                "description": description,
                "price": price
            }
            
            if price_bucket.lower() == "low" and price < 15:
                items.append(item_data)
            elif price_bucket.lower() == "medium" and 15 <= price <= 30:
                items.append(item_data)
            elif price_bucket.lower() == "high" and price > 30:
                items.append(item_data)
                
        return items