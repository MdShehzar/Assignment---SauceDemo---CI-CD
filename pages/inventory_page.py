
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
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
        return [
            element.text
            for element in self.driver.find_elements(*self.NAMES)
        ]

    def prices(self):
        return [
            float(element.text.replace("$", ""))
            for element in self.driver.find_elements(*self.PRICES)
        ]

    def click_product_button(self, product_name, button_text):
        locator = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')]"
            f"[.//div[contains(@class,'inventory_item_name') "
            f"and normalize-space()='{product_name}']]//button"
        )

        def click_button(driver):
            button = driver.find_element(*locator)

            if button.text.strip().lower() != button_text.lower():
                return False

            button.click()
            return True

        WebDriverWait(
            self.driver,
            10,
            ignored_exceptions=(StaleElementReferenceException,)
        ).until(click_button)

    def add(self, product_name):
        self.click_product_button(product_name, "Add to cart")

    def remove(self, product_name):
        self.click_product_button(product_name, "Remove")

    def open_cart(self):
        self.clickable(self.CART_LINK).click()
        self.wait.until(EC.url_contains("cart.html"))

    def sort(self, value):
        from selenium.webdriver.support.ui import Select

        Select(self.visible(self.SORT)).select_by_value(value)
        self.wait.until(
            lambda driver: len(driver.find_elements(*self.NAMES)) == 6
        )

    def open_product(self, name):
        for element in self.driver.find_elements(*self.NAMES):
            if element.text == name:
                element.click()
                return

        raise AssertionError(f"Product not found: {name}")
