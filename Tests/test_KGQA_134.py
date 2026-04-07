from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=1000)
        page = browser.new_page()

        # Instantiate POM
        login_p = LoginPage(page)

        # Logic
        login_p.navigate()
        login_p.login("standard_user", "secret_sauce")

        # Assertion
        inventory_p = InventoryPage(page)
        assert "Products" in inventory_p.get_title()

        print("Test Passed!")
        browser.close()

if __name__ == "__main__":
    run()