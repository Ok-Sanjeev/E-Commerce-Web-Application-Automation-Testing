"""Functional tests for Product Search & Category Filtering (positive, negative, boundary)."""

import pytest
from pages.catalog_page import CatalogPage


@pytest.mark.search
@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.positive
def test_search_product_by_keyword_and_category(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    catalog.search(query="Keyboard", category="Electronics")

    names = catalog.get_product_names()
    assert names == ["Wireless Mechanical Keyboard"]


@pytest.mark.search
@pytest.mark.regression
@pytest.mark.positive
def test_search_case_insensitive_partial_match(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    catalog.search(query="mouse", category="All")

    names = catalog.get_product_names()
    assert "Ergonomic Gaming Mouse" in names


@pytest.mark.search
@pytest.mark.regression
@pytest.mark.negative
@pytest.mark.parametrize("query", ["NonExistentWidgetXYZ", "'; DROP TABLE products; --", "@@@###$$$"])
def test_search_no_results_for_invalid_or_unknown_query(driver, app_url, query):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()
    catalog.search(query=query, category="All")

    assert catalog.has_no_results()
    assert catalog.get_product_names() == []


@pytest.mark.search
@pytest.mark.regression
@pytest.mark.boundary
def test_search_query_boundary_lengths(driver, app_url):
    catalog = CatalogPage(driver, app_url)
    catalog.open_page()

    # Empty query returns full catalog (6 products)
    catalog.search(query="", category="All")
    assert len(catalog.get_product_names()) == 6

    # 100-character query is accepted (exact max boundary)
    catalog.search(query="a" * 100, category="All")
    assert catalog.has_no_results()

    # 101-character query exceeds max boundary and shows validation error
    catalog.search(query="a" * 101, category="All")
    assert "cannot exceed 100 characters" in catalog.get_error_message()
