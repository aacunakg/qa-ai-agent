from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

        #General elements
        self.title = ".title"
        self.cart_badge = ".shopping_cart_badge"
        self.cart_link = ".shopping_cart_link"

        #INVENTORY
        self.add_backpack_btn = "[id='add-to-cart-sauce-labs-backpack']"
        self.add_bike_lighting_btn = "[id='add-to-cart-sauce-labs-bike-light']"
        self.add_bolt_shirt_btn = "[id='add-to-cart-sauce-labs-bolt-t-shirt']"
        self.add_fleece_jacket_btn = "[id='add-to-cart-sauce-labs-fleece-jacket']"
        self.add_onesie_btn = "[id='add-to-cart-sauce-labs-onesie']"
        self.add_red_tshirt_btn = "[id='add-to-cart-test.allthethings()-t-shirt-(red)']"

    def add_backpack(self):
        self.page.click(self.add_backpack_btn)

    def add_bike_lightning(self):
        self.page.click(self.add_bike_lighting_btn)

    def add_bolt_shirt(self):
        self.page.click(self.add_bolt_shirt_btn)

    def add_jacket(self):
        self.page.click(self.add_fleece_jacket_btn)

    def add_onesie(self):
        self.page.click(self.add_onesie_btn)

    def add_red_tshirt(self):
        self.page.click(self.add_red_tshirt_btn)

    def get_cart_badge_count(self):
        """Returns the number shown on the cart icon (e.g. '2')"""
        return self.page.inner_text(self.cart_badge)

    def go_to_cart(self):
        """Navigates to the cart page"""
        self.page.click(self.cart_link)

    def get_title(self):
        """Returns the page header text (e.g. 'Products')"""
        return self.page.locator(".title").inner_text()