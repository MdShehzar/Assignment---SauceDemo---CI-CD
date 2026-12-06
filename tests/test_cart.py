from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

PRODUCT = "Sauce Labs Backpack"

def signed_in(driver, wait):
    BasePage(driver, wait).login()
    page = InventoryPage(driver, wait)
    page.wait_loaded()
    return page

def test_TC03_add_named_product_cart_has_quantity_one(driver, wait):
    page = signed_in(driver, wait)
    page.add(PRODUCT)
    page.open_cart()
    cart = CartPage(driver, wait)
    wait.until(lambda d: PRODUCT in cart.names())
    assert cart.names() == [PRODUCT]
    assert cart.quantities() == ["1"]

def test_TC04_add_then_remove_product_cart_empty(driver, wait):
    page = signed_in(driver, wait)
    page.add(PRODUCT)
    page.remove(PRODUCT)
    assert driver.find_elements(*page.BADGE) == []
    page.open_cart()
    assert driver.find_elements(*CartPage.ITEMS) == []

def test_TC12_two_products_cart_badge_and_names(driver, wait):
    page = signed_in(driver, wait)
    products = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]

    for product in products:
        page.add(product)

    wait.until(
        lambda d: d.find_element(*page.BADGE).text == "2"
    )

    page.open_cart()
    cart = CartPage(driver, wait)

    wait.until(lambda d: set(cart.names()) == set(products))

    assert set(cart.names()) == set(products)

def test_TC13_continue_shopping_preserves_cart_item(driver, wait):
    page = signed_in(driver, wait)
    page.add(PRODUCT)
    page.open_cart()

    wait.until(EC.element_to_be_clickable(CartPage.CONTINUE)).click()

    page.wait_loaded()
    assert driver.find_element(*page.BADGE).text == "1"

    page.open_cart()
    wait.until(lambda d: PRODUCT in CartPage(driver, wait).names())
    assert PRODUCT in CartPage(driver, wait).names()


def test_TC15_cancel_checkout_returns_to_cart_with_item(driver, wait):
    page = signed_in(driver, wait)
    page.add(PRODUCT)
    page.open_cart()

    wait.until(EC.element_to_be_clickable(CartPage.CHECKOUT)).click()
    wait.until(EC.url_contains("checkout-step-one.html"))

    wait.until(EC.element_to_be_clickable((By.ID, "cancel"))).click()
    wait.until(EC.url_contains("cart.html"))

    wait.until(lambda d: PRODUCT in CartPage(driver, wait).names())
    assert PRODUCT in CartPage(driver, wait).names()