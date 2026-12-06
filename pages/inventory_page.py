from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    def wait_loaded(self):
        self.visible(self.TITLE)
        self.wait.until(EC.url_contains("inventory.html"))

    def names(self):
        return [e.text for e in self.driver.find_elements(*self.NAMES)]

    def prices(self):
        return [float(e.text.replace("$", "")) for e in self.driver.find_elements(*self.PRICES)]

    def add(self, product_name):
        item = next(e for e in self.driver.find_elements(*self.ITEMS)
                    if e.find_element(*self.NAMES).text == product_name)
        item.find_element(By.TAG_NAME, "button").click()

    def remove(self, product_name):
        item = next(e for e in self.driver.find_elements(*self.ITEMS)
                    if e.find_element(*self.NAMES).text == product_name)
        item.find_element(By.TAG_NAME, "button").click()

    def open_cart(self):
        self.clickable(self.CART_LINK).click()
        self.wait.until(EC.url_contains("cart.html"))

    def sort(self, value):
        from selenium.webdriver.support.ui import Select
        Select(self.visible(self.SORT)).select_by_value(value)
        self.wait.until(lambda d: len(d.find_elements(*self.NAMES)) == 6)

    def open_product(self, name):
        for element in self.driver.find_elements(*self.NAMES):
            if element.text == name:
                element.click()
                return
        raise AssertionError(f"Product not found: {name}")
