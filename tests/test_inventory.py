from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage

def inventory(driver, wait):
    BasePage(driver, wait).login()
    page = InventoryPage(driver, wait)
    page.wait_loaded()
    return page

def test_TC09_product_detail_name_and_price_match_inventory(driver, wait):
    page = inventory(driver, wait)
    name = "Sauce Labs Backpack"
    card = next(e for e in driver.find_elements(*page.ITEMS)
                if e.find_element(*page.NAMES).text == name)
    listing_price = card.find_element(*page.PRICES).text
    page.open_product(name)
    detail_name = wait.until(lambda d: d.find_element(By.CLASS_NAME, "inventory_details_name")).text
    detail_price = driver.find_element(By.CLASS_NAME, "inventory_details_price").text
    assert detail_name == name
    assert detail_price == listing_price

def test_TC10_sort_price_low_to_high_numeric_order(driver, wait):
    page = inventory(driver, wait)
    page.sort("lohi")
    prices = page.prices()
    assert len(prices) == 6
    assert prices == sorted(prices)

def test_TC11_sort_name_z_to_a_descending_order(driver, wait):
    page = inventory(driver, wait)
    page.sort("za")
    names = page.names()
    assert len(names) == 6
    assert names == sorted(names, reverse=True)
