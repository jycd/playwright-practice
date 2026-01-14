from playwright.sync_api import Page
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # Step 1: Information
        self.first_name_input = page.locator("[data-test='firstName']")
        self.last_name_input = page.locator("[data-test='lastName']")
        self.postal_code_input = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.error_message = page.locator("[data-test='error']")
        
        # Step 2: Overview
        self.finish_button = page.locator("[data-test='finish']")
        self.cancel_button = page.locator("[data-test='cancel']")
        
        # Step 3: Complete
        self.complete_header = page.locator("[data-test='complete-header']")
        self.back_home_button = page.locator("[data-test='back-to-products']")

    def fill_information(self, first_name, last_name, postal_code):
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_checkout(self):
        self.finish_button.click()

    def get_complete_message(self) -> str:
        return self.complete_header.inner_text()

    def get_error_message(self) -> str:
        return self.error_message.inner_text()