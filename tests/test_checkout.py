"""Functional tests for Checkout Workflow (positive, negative, boundary)."""

import pytest
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.checkout
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.positive
def test_checkout_valid_order(authenticated_driver, app_url):
    catalog = CatalogPage(authenticated_driver, app_url)
    catalog.open_page()
    catalog.add_product_to_cart(product_id=2, quantity=2)  # 2 * $49.50 = $99.00

    cart = CartPage(authenticated_driver, app_url)
    cart.open_page()
    cart.proceed_to_checkout()

    checkout = CheckoutPage(authenticated_driver, app_url)
    checkout.submit_order(
        full_name="Jane Doe",
        address="123 QA Automation Ave",
        zip_code="94043",
        card_number="4111111111111111",
        expiry="12/28",
        cvv="123",
    )

    assert checkout.is_order_confirmed()
    assert checkout.get_order_id().startswith("ORD-")
    assert checkout.get_order_total() == "$99.00"


@pytest.mark.checkout
@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize(
    "zip_code,card,expiry,cvv,expected_error",
    [
        ("1234", "4111111111111111", "12/28", "123", "ZIP code must be 5 or 6 digits."),
        ("94043", "411111111111", "12/28", "123", "Card number must be 16 digits."),
        ("94043", "4111111111111111", "13/28", "123", "Expiry must be in MM/YY format."),
        ("94043", "4111111111111111", "12/28", "12", "CVV must be 3 or 4 digits."),
    ],
)
def test_checkout_negative_payment_and_shipping(
    authenticated_driver, app_url, zip_code, card, expiry, cvv, expected_error
):
    catalog = CatalogPage(authenticated_driver, app_url)
    catalog.open_page()
    catalog.add_product_to_cart(product_id=3, quantity=1)

    checkout = CheckoutPage(authenticated_driver, app_url)
    checkout.open_page()
    checkout.submit_order("Jane Doe", "123 QA Ave", zip_code, card, expiry, cvv)
    assert expected_error in checkout.get_error_message()


@pytest.mark.checkout
@pytest.mark.regression
@pytest.mark.negative
def test_checkout_requires_authentication(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    catalog.add_product_to_cart(product_id=1, quantity=1)

    checkout = CheckoutPage(driver, app_url)
    checkout.open_page()
    assert "/login" in driver.current_url


@pytest.mark.checkout
@pytest.mark.regression
@pytest.mark.boundary
@pytest.mark.parametrize(
    "zip_code,cvv,should_succeed",
    [
        ("10001", "123", True),     # 5-digit ZIP, 3-digit CVV (min boundaries)
        ("560001", "1234", True),   # 6-digit ZIP, 4-digit CVV (max boundaries)
        ("1000", "123", False),     # 4-digit ZIP (below min)
        ("1000001", "123", False),  # 7-digit ZIP (above max)
    ],
)
def test_checkout_zip_and_cvv_boundaries(authenticated_driver, app_url, zip_code, cvv, should_succeed):
    catalog = CatalogPage(authenticated_driver, app_url)
    catalog.open_page()
    catalog.add_product_to_cart(product_id=6, quantity=1)

    checkout = CheckoutPage(authenticated_driver, app_url)
    checkout.open_page()
    checkout.submit_order("Jane Doe", "123 QA Ave", zip_code, "4111111111111111", "08/29", cvv)

    if should_succeed:
        assert checkout.is_order_confirmed()
    else:
        assert checkout.get_error_message() != ""
