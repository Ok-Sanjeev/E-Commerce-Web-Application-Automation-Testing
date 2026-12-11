"""End-to-End Regression Suite across Registration -> Login -> Search -> Cart -> Checkout."""

import uuid
import pytest
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
@pytest.mark.smoke
@pytest.mark.positive
def test_full_ecommerce_e2e_journey(driver, app_url):
    unique = uuid.uuid4().hex[:6]
    email = f"e2e_{unique}@shopqa.test"
    password = "E2eUser123!"

    # 1. Register new user
    register_page = RegisterPage(driver, app_url)
    register_page.open_page()
    register_page.register(f"e2e_{unique}", email, password)

    # 2. Authenticate
    login_page = LoginPage(driver, app_url)
    assert "/login" in login_page.current_url
    login_page.login(email, password)
    assert login_page.is_logged_in()

    # 3. Search product
    catalog = CatalogPage(driver, app_url)
    catalog.search(query="Headphones", category="Audio")
    assert "Noise Cancelling Headphones" in catalog.get_product_names()

    # 4. Add to cart and verify cart total
    catalog.add_product_to_cart(product_id=4, quantity=2)  # 2 * $149.99 = $299.98
    cart = CartPage(driver, app_url)
    cart.open_page()
    assert cart.get_total() == "$299.98"

    # 5. Checkout and verify order confirmation
    cart.proceed_to_checkout()
    checkout = CheckoutPage(driver, app_url)
    checkout.submit_order(
        full_name="E2E Tester",
        address="742 Evergreen Terrace",
        zip_code="94043",
        card_number="4111111111111111",
        expiry="11/28",
        cvv="999",
    )
    assert checkout.is_order_confirmed()
    assert checkout.get_order_total() == "$299.98"
