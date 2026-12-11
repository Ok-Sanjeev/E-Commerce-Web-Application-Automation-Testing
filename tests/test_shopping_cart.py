"""Functional tests for Shopping Cart (positive, negative, boundary)."""

import pytest
from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage


@pytest.mark.cart
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.positive
def test_add_update_and_remove_cart_item(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    catalog.add_product_to_cart(product_id=1, quantity=2)

    assert catalog.get_cart_badge_count() == 2

    cart = CartPage(driver, app_url)
    cart.open_page()
    assert cart.get_item_count() == 1
    assert cart.get_total() == "$179.98"

    # Update quantity to 3
    cart.update_quantity(product_id=1, quantity=3)
    assert cart.get_total() == "$269.97"

    # Remove item
    cart.remove_item(product_id=1)
    assert cart.is_empty()


@pytest.mark.cart
@pytest.mark.regression
@pytest.mark.negative
def test_out_of_stock_product_cannot_be_added(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    # Product 5 ("4K Webcam Pro") has stock=0
    assert not catalog.is_add_to_cart_enabled(product_id=5)


@pytest.mark.cart
@pytest.mark.regression
@pytest.mark.boundary
def test_cart_quantity_stock_boundaries(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    # Product 4 ("Noise Cancelling Headphones") has stock=3
    catalog.add_product_to_cart(product_id=4, quantity=3)
    assert catalog.get_cart_badge_count() == 3

    cart = CartPage(driver, app_url)
    cart.open_page()
    # Exceeding stock (4 > 3) shows error
    cart.update_quantity(product_id=4, quantity=4)
    assert "exceeds available stock (3)" in cart.get_error_message()

    # Setting quantity to 0 removes item from cart
    cart.update_quantity(product_id=4, quantity=0)
    assert cart.is_empty()
