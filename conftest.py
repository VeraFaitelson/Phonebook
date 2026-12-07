"""Pytest fixtures for browser setup, user authentication, and test reporting."""

import logging
import os
import re
from datetime import datetime
from pathlib import Path

import allure
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from models.user import User
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from pages.login_page import LoginPage
from utils.data_generator import generate_contact
from utils.logger_config import configure_logger
from utils.selenium_listener import EventSeleniumListener

load_dotenv()

BASE_URL = "https://telranedu.pages.dev/"
SCREENSHOTS_DIR = Path("screenshots")

DEFAULT_USER = User(
    email=os.getenv("TEST_USER_EMAIL", ""),
    password=os.getenv("TEST_USER_PASSWORD", ""),
)

configure_logger()
logger = logging.getLogger(__name__)

def pytest_addoption(parser):
    """Registers custom CLI options for browser selection and headless mode"""
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome, firefox, edge")
    parser.addoption("--headless", action="store_true", default=False, help="Run browser in headless mode")


@pytest.fixture
def driver(request):
    """Initializes selected WebDriver before a test and closes it afterward."""
    browser_name = request.config.getoption("browser").lower()
    headless = request.config.getoption("headless")
    logger.info("=== Start test: %s (browser: %s, headless: %s) ===", request.node.name, browser_name, headless)

    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        browser = webdriver.Firefox(options=options)
    elif browser_name == "edge":
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")
        browser = webdriver.Edge(options=options)
    else:
        raise ValueError(f"Invalid browser: {browser_name}")

    if not headless:
        browser.maximize_window()

    browser.get(BASE_URL)

    yield browser

    logger.info("=== End test: %s ===\n", request.node.name)
    browser.quit()

@pytest.fixture
def authenticated(driver):
    """Logs in as the default test user and returns the authenticated driver."""
    logger.debug("Running 'authenticated' fixture setup")
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_login_form(DEFAULT_USER)
    login_page.click_on_login_button()

    assert login_page.is_sign_out_displayed(), "Failed to log in inside 'authenticated' fixture"

    return driver


@pytest.fixture
def ensure_min_contacts(authenticated):
    """Ensures at least one contact exists in the list before running removal tests."""
    contacts_page = ContactsPage(authenticated)
    contact_page = ContactPage(authenticated)

    if contacts_page.get_contact_cards_number() < 1:
        logger.debug("No contacts found; creating a precondition contact")
        contact_page.create_contact_steps(generate_contact())
        contacts_page.open_contacts_list()

    return authenticated


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Saves the result of each test stage (setup, call, teardown) onto the test item."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"report_{report.when}", report)


@pytest.fixture(autouse=True)
def save_screenshot(request, driver):
    """Captures a timestamped screenshot on failure and attaches it to the Allure report."""
    yield

    setup_report = getattr(request.node, "report_setup", None)
    call_report = getattr(request.node, "report_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', "_", request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)
        allure.attach.file(
            str(screenshot_path),
            name=filename,
            attachment_type=allure.attachment_type.PNG,
        )
