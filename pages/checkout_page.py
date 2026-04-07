from playwright.sync_api import Page


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        # Step 1: Info
        self.first_name = "#first-name"
        self.last_name = "#last-name"
        self.zip_code = "#postal-code"
        self.continue_btn = "#continue"

        # Step 2: Overview
        self.finish_btn = "#finish"

        # Step 3: Complete
        self.complete_header = ".complete-header"

    def fill_info(self, fname, lname, zip):
        self.page.fill(self.first_name, fname)
        self.page.fill(self.last_name, lname)
        self.page.fill(self.zip_code, zip)
        self.page.click(self.continue_btn)

    def click_finish(self):
        self.page.click(self.finish_btn)

    def get_complete_message(self):
        """Returns the final success message e.g. 'Thank you for your order!'"""
        self.page.wait_for_selector(self.complete_header)
        return self.page.locator(self.complete_header).inner_text()