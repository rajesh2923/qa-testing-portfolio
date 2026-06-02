from selenium.webdriver.common.by import By
from automation.pages.base_page import BasePage


class ProductsPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def is_products_page_visible(self):
        return self.is_visible(self.TITLE)

    def get_inventory_count(self):
        return len(self.driver.find_elements(*self.INVENTORY_ITEMS))

    def add_backpack_to_cart(self):
        self.click(self.ADD_BACKPACK)

    def get_cart_badge_count(self):
        return self.get_text(self.CART_BADGE)
