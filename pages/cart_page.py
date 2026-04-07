from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.checkout_btn = "#checkout"
        self.continue_shopping_btn = "#continue-shopping"
        self.cart_badge = ".shopping_cart_badge"

    def click_checkout(self):
        self.page.click(self.checkout_btn)

    def get_cart_badge_count(self):
        return self.page.inner_text(self.cart_badge)


