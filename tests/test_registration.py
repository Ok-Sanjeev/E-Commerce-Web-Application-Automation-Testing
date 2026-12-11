"""Functional tests for User Registration (positive, negative, boundary)."""

import uuid
import pytest
from pages.register_page import RegisterPage
from pages.login_page import LoginPage


@pytest.mark.registration
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.positive
def test_register_valid_user(driver, app_url):
    unique = uuid.uuid4().hex[:6]
    register_page = RegisterPage(driver, app_url)
    register_page.open_page()
    register_page.register(f"user_{unique}", f"user_{unique}@example.com", "StrongPass1!")

    login_page = LoginPage(driver, app_url)
    assert "/login" in login_page.current_url
    assert "Registration successful" in login_page.get_success_message()


@pytest.mark.registration
@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize(
    "username,email,password,confirm,expected_error",
    [
        ("", "a@b.com", "StrongPass1!", "StrongPass1!", "All fields are required."),
        ("validuser", "invalid-email", "StrongPass1!", "StrongPass1!", "Invalid email format."),
        ("validuser", "demo@shopqa.test", "StrongPass1!", "StrongPass1!", "Email is already registered."),
        ("validuser", "new1@example.com", "onlyletters", "onlyletters", "Password must contain at least one letter and one number."),
        ("validuser", "new2@example.com", "StrongPass1!", "Different1!", "Passwords do not match."),
    ],
)
def test_register_negative_cases(driver, app_url, username, email, password, confirm, expected_error):
    register_page = RegisterPage(driver, app_url)
    register_page.open_page()
    register_page.register(username, email, password, confirm)
    assert expected_error in register_page.get_error_message()


@pytest.mark.registration
@pytest.mark.regression
@pytest.mark.boundary
@pytest.mark.parametrize(
    "username,password,should_succeed",
    [
        ("ab", "Pass1234", False),           # username length 2 (below min 3)
        ("abc", "Pass1234", True),           # username length 3 (exact min)
        ("a" * 20, "Pass1234", True),        # username length 20 (exact max)
        ("a" * 21, "Pass1234", False),       # username length 21 (above max 20)
        ("validusr", "Pass123", False),      # password length 7 (below min 8)
        ("validusr", "Pass1234", True),      # password length 8 (exact min)
        ("validusr", "P" + "a" * 30 + "1", True),   # password length 32 (exact max)
        ("validusr", "P" + "a" * 31 + "1", False),  # password length 33 (above max 32)
    ],
)
def test_register_boundary_lengths(driver, app_url, username, password, should_succeed):
    unique = uuid.uuid4().hex[:6]
    register_page = RegisterPage(driver, app_url)
    register_page.open_page()
    register_page.register(username, f"bnd_{unique}@example.com", password)

    if should_succeed:
        assert "/login" in driver.current_url
    else:
        assert register_page.get_error_message() != ""
