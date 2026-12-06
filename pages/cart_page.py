from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    CHECKOUT = (By.ID, "checkout")
    CONTINUE = (By.ID, "continue-shopping")

    def names(self):
        return [e.text for e in self.driver.find_elements(*self.NAMES)]

    def quantities(self):
        return [e.text for e in self.driver.find_elements(*self.QUANTITIES)]
