from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

PRODUCT = "Sauce Labs Backpack"

def start_checkout(driver, wait, products=(PRODUCT,)):
    BasePage(driver, wait).login()
    page = InventoryPage(driver, wait)
    page.wait_loaded()

    for product in products:
        page.add(product)

    page.open_cart()

    wait.until(EC.element_to_be_clickable(CartPage.CHECKOUT)).click()
    wait.until(EC.url_contains("checkout-step-one.html"))
    wait.until(EC.visibility_of_element_located(CheckoutPage.FIRST))


def test_TC05_missing_required_checkout_field_blocks_progress(driver, wait):
    start_checkout(driver, wait)
    driver.find_element(*CheckoutPage.FIRST).send_keys("QA")
    driver.find_element(*CheckoutPage.LAST).send_keys("Tester")
    wait.until(EC.element_to_be_clickable(CheckoutPage.CONTINUE)).click()

    error = wait.until(lambda d: d.find_element(*CheckoutPage.ERROR))
    assert "postal code" in error.text.lower()
    assert "checkout-step-one" in driver.current_url


def test_TC06_complete_checkout_shows_order_confirmation(driver, wait):
    start_checkout(driver, wait)
    CheckoutPage(driver, wait).fill_customer()
    wait.until(EC.element_to_be_clickable(CheckoutPage.CONTINUE)).click()
    wait.until(lambda d: "checkout-step-two" in d.current_url)

    driver.find_element(*CheckoutPage.FINISH).click()
    complete = wait.until(lambda d: d.find_element(By.CLASS_NAME, "complete-header"))
    assert "thank you for your order" in complete.text.lower()


def test_TC14_two_item_subtotal_and_total_calculation(driver, wait):
    products = ("Sauce Labs Backpack", "Sauce Labs Bike Light")

    start_checkout(driver, wait, products)
    CheckoutPage(driver, wait).fill_customer()
    wait.until(EC.element_to_be_clickable(CheckoutPage.CONTINUE)).click()
    wait.until(lambda d: "checkout-step-two" in d.current_url)

    item_prices = [
        float(x.text.replace("$", ""))
        for x in driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    ]

    subtotal_text = driver.find_element(By.CLASS_NAME, "summary_subtotal_label").text
    tax_text = driver.find_element(By.CLASS_NAME, "summary_tax_label").text
    total_text = driver.find_element(By.CLASS_NAME, "summary_total_label").text

    subtotal = float(subtotal_text.split("$")[-1])
    tax = float(tax_text.split("$")[-1])
    total = float(total_text.split("$")[-1])

    assert len(item_prices) == 2
    assert round(sum(item_prices), 2) == round(subtotal, 2)
    assert round(subtotal + tax, 2) == round(total, 2)
