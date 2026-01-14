from playwright.sync_api import Page
from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator("[data-test='inventory-item']")
        self.checkout_button = page.locator("[data-test='checkout']")
        self.continue_shopping_button = page.locator("[data-test='continue-shopping']")

    def get_item_names(self) -> list[str]:
        return self.page.locator("[data-test='inventory-item-name']").all_inner_texts()

    def remove_item(self, item_name: str):
        # Convert item name to data-test format (lowercase, spaces to hyphens)
        item_slug = item_name.lower().replace(" ", "-")
        self.page.locator(f"[data-test='remove-{item_slug}']").click()

    def checkout(self):
        self.checkout_button.click()