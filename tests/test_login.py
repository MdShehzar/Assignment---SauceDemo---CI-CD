from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.inventory_page import InventoryPage
from pages.base_page import BasePage

def test_TC01_valid_login_shows_inventory(driver, wait):
    BasePage(driver, wait).login()
    page = InventoryPage(driver, wait)
    page.wait_loaded()
    assert len(driver.find_elements(*page.ITEMS)) == 5, "Intentional CI/CD failure experiment"

def test_TC02_invalid_password_shows_error(driver, wait):
    BasePage(driver, wait).login(password="wrong_password")
    error = wait.until(lambda d: d.find_element(By.CSS_SELECTOR, "[data-test='error']"))
    assert "do not match" in error.text.lower()
    assert "saucedemo.com" in driver.current_url
    assert driver.find_element(By.ID, "login-button").is_displayed()

def test_TC07_locked_out_user_shows_locked_error(driver, wait):
    BasePage(driver, wait).login(username="locked_out_user")
    error = wait.until(lambda d: d.find_element(By.CSS_SELECTOR, "[data-test='error']"))
    assert "locked out" in error.text.lower()
    assert driver.find_element(By.ID, "login-button").is_displayed()


def test_TC08_login_then_logout_returns_to_login(driver, wait):
    BasePage(driver, wait).login()
    InventoryPage(driver, wait).wait_loaded()
    menu_button = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "react-burger-menu-btn")
        )
    )
    menu_button.click()
    logout = wait.until(
        EC.element_to_be_clickable(
            (By.ID, "logout_sidebar_link")
        )
    )
    logout.click()
    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "login-button")
        )
    )
    assert driver.find_element(By.ID, "user-name").is_displayed()
    assert "saucedemo.com" in driver.current_url

