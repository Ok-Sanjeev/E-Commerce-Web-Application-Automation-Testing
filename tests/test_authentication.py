"""Functional tests for User Authentication (positive, negative, boundary)."""

import uuid
import pytest
from pages.login_page import LoginPage
from pages.register_page import RegisterPage


@pytest.mark.auth
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.positive
def test_login_and_logout_valid_user(driver, app_url):
    login_page = LoginPage(driver, app_url)
    login_page.open_page()
    login_page.login("demo@shopqa.test", "DemoPass123!")

    assert "/catalog" in login_page.current_url
    assert login_page.is_logged_in()

    login_page.logout()
    assert "/login" in login_page.current_url
    assert "logged out" in login_page.get_success_message().lower()


@pytest.mark.auth
@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize(
    "email,password,expected_error",
    [
        ("", "DemoPass123!", "Email and password are required."),
        ("demo@shopqa.test", "", "Email and password are required."),
        ("nonexistent@shopqa.test", "DemoPass123!", "Invalid email or password."),
        ("demo@shopqa.test", "WrongPass999!", "Invalid email or password."),
    ],
)
def test_login_negative_cases(driver, app_url, email, password, expected_error):
    login_page = LoginPage(driver, app_url)
    login_page.open_page()
    login_page.login(email, password)
    assert expected_error in login_page.get_error_message()


@pytest.mark.auth
@pytest.mark.regression
@pytest.mark.boundary
def test_login_lockout_on_five_failed_attempts(driver, app_url):
    unique = uuid.uuid4().hex[:6]
    email = f"lock_{unique}@example.com"
    register_page = RegisterPage(driver, app_url)
    register_page.open_page()
    register_page.register(f"lock_{unique}", email, "ValidPass1!")

    login_page = LoginPage(driver, app_url)
    for attempt in range(4):
        login_page.login(email, "WrongPass1!")
        assert "Invalid email or password." in login_page.get_error_message()

    # 5th failed attempt triggers account lockout
    login_page.login(email, "WrongPass1!")
    assert "Account is locked" in login_page.get_error_message()

    # Even with valid password, locked account cannot sign in
    login_page.login(email, "ValidPass1!")
    assert "Account is locked" in login_page.get_error_message()
