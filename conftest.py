import os
import re
import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support.ui import WebDriverWait

REPORT_DIR = Path("reports")
SCREENSHOT_DIR = Path("screenshots")

@pytest.fixture
def driver(request):
    REPORT_DIR.mkdir(exist_ok=True)
    SCREENSHOT_DIR.mkdir(exist_ok=True)

    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    browser = webdriver.Edge(options=options)
    browser.set_page_load_timeout(30)
    browser.implicitly_wait(0)
    request.node.driver = browser
    yield browser
    browser.quit()

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        browser = getattr(item, "driver", None)
        if browser:
            SCREENSHOT_DIR.mkdir(exist_ok=True)
            safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
            path = SCREENSHOT_DIR / f"{safe_name}.png"
            try:
                browser.save_screenshot(str(path))
                report.sections.append(("Failure screenshot", str(path)))
            except Exception as exc:
                report.sections.append(("Screenshot error", str(exc)))
