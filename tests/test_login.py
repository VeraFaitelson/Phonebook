"""Tests for user login functionality (positive and negative scenarios)"""
import allure

from conftest import DEFAULT_USER
from models.user import User
from pages.login_page import LoginPage
from utils.data_generator import generate_unique_email

# Test data constants for negative scenarios
INVALID_EMAIL = "testQAgmailcom"
INVALID_PASSWORD = "test"


@allure.feature("User Authentication")
@allure.story("User Login")
@allure.severity(allure.severity_level.BLOCKER)
@allure.title("Successful login with valid credentials")
def test_valid_login_success(driver):
    """Verify successful login with valid credentials"""
    login_page = LoginPage(driver)

    login_page.open_login_page()
    login_page.fill_login_form(DEFAULT_USER)
    login_page.click_on_login_button()

    with allure.step("Verify 'Sign Out' button is displayed after login"):
        assert login_page.is_sign_out_displayed()


@allure.feature("User Authentication")
@allure.story("User Login Validation")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Negative: login with invalid email format and valid password")
def test_with_invalid_email_and_valid_password(driver):
    """Verify error alert appears when email format is invalid"""
    login_page = LoginPage(driver)
    user = User(INVALID_EMAIL, DEFAULT_USER.password)

    login_page.open_login_page()
    login_page.fill_login_form(user)
    login_page.click_on_login_button()

    with allure.step("Verify 'Wrong email or password' alert appears and accept it"):
        alert_text = login_page.get_alert_text()
        assert "Wrong email or password" in alert_text
        login_page.accept_alert()


@allure.feature("User Authentication")
@allure.story("User Login Validation")
@allure.severity(allure.severity_level.CRITICAL)
@allure.title("Negative: login with valid email and invalid password")
def test_with_valid_email_and_invalid_password(driver):
    """Verify error alert appears when password is incorrect"""
    login_page = LoginPage(driver)
    user = User(DEFAULT_USER.email, INVALID_PASSWORD)

    login_page.open_login_page()
    login_page.fill_login_form(user)
    login_page.click_on_login_button()

    with allure.step("Verify 'Wrong email or password' alert appears and accept it"):
        alert_text = login_page.get_alert_text()
        assert alert_text == "Wrong email or password"
        login_page.accept_alert()


@allure.feature("User Authentication")
@allure.story("User Login Validation")
@allure.severity(allure.severity_level.NORMAL)
@allure.title("Negative: login with unregistered email")
def test_login_unregistered_user(driver):
    """Verify error alert appears for a non-existent user"""
    login_page = LoginPage(driver)
    user = User(generate_unique_email(), DEFAULT_USER.password)

    login_page.open_login_page()
    login_page.fill_login_form(user)
    login_page.click_on_login_button()

    with allure.step("Verify 'Wrong email or password' alert appears and accept it"):
        alert_text = login_page.get_alert_text()
        assert alert_text == "Wrong email or password"
        login_page.accept_alert()
