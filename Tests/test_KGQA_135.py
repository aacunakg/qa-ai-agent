from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Instantiate POM
        login_p = LoginPage(page)
        inventory_p = InventoryPage(page)
        cart_p = CartPage(page)

        # Logic
        login_p.navigate()
        login_p.login("standard_user", "secret_sauce")

        inventory_p.add_backpack()
        inventory_p.add_red_tshirt()

        inventory_p.go_to_cart()

        actual_count = cart_p.get_cart_badge_count()
        assert actual_count == "2"

        print("Test Passed!")
        browser.close()

if __name__ == "__main__":
    run()