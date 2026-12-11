# E-Commerce Test Scenarios & Functional Test Cases Matrix

This document defines the functional test scenarios across all five E-Commerce workflows, covering **Positive**, **Negative**, and **Boundary** test conditions.

| Test ID | Workflow | Condition Type | Scenario Description | Expected Result | Automated Test |
|---|---|---|---|---|---|
| TC-REG-01 | Registration | Positive | Register with valid username (3-20 chars), valid email, and strong password (8-32 chars, letter+number) | Redirect to `/login` with success message | `test_register_valid_user` |
| TC-REG-02 | Registration | Negative | Submit empty required fields | Error: `All fields are required.` | `test_register_negative_cases` |
| TC-REG-03 | Registration | Negative | Submit malformed email address | Error: `Invalid email format.` | `test_register_negative_cases` |
| TC-REG-04 | Registration | Negative | Register with an already-existing email | Error: `Email is already registered.` | `test_register_negative_cases` |
| TC-REG-05 | Registration | Negative | Password missing digits or mismatched confirmation | Validation error displayed | `test_register_negative_cases` |
| TC-REG-06 | Registration | Boundary | Username length 2, 3, 20, 21; Password length 7, 8, 32, 33 | 3..20 and 8..32 succeed; out-of-bounds rejected | `test_register_boundary_lengths` |
| TC-AUTH-01 | Authentication | Positive | Login with valid credentials and logout | Redirect to `/catalog`, user badge shown; logout returns to `/login` | `test_login_and_logout_valid_user` |
| TC-AUTH-02 | Authentication | Negative | Missing email/password, unknown email, or wrong password | Appropriate error message displayed | `test_login_negative_cases` |
| TC-AUTH-03 | Authentication | Boundary | 5 consecutive failed login attempts | Account locked on 5th failure; subsequent valid login blocked | `test_login_lockout_on_five_failed_attempts` |
| TC-SRCH-01 | Product Search | Positive | Search by exact keyword + category filter | Matching product(s) displayed | `test_search_product_by_keyword_and_category` |
| TC-SRCH-02 | Product Search | Positive | Case-insensitive partial keyword match | Matching products returned | `test_search_case_insensitive_partial_match` |
| TC-SRCH-03 | Product Search | Negative | Unknown product, special characters, SQL injection string | Empty state `No products found` | `test_search_no_results_for_invalid_or_unknown_query` |
| TC-SRCH-04 | Product Search | Boundary | Empty query (all products), 100-char query (max), 101-char query (exceeds max) | 101-char query shows length validation error | `test_search_query_boundary_lengths` |
| TC-CART-01 | Shopping Cart | Positive | Add item, update quantity, verify subtotal/total, remove item | Totals recalculate accurately; cart empties on remove | `test_add_update_and_remove_cart_item` |
| TC-CART-02 | Shopping Cart | Negative | Attempt to add out-of-stock item (`stock = 0`) | `Add to Cart` button is disabled | `test_out_of_stock_product_cannot_be_added` |
| TC-CART-03 | Shopping Cart | Boundary | Add max stock (`3`), update above stock (`4`), update to `0` | `4` rejected with stock error; `0` removes item | `test_cart_quantity_stock_boundaries` |
| TC-CHK-01 | Checkout | Positive | Complete checkout with valid shipping and 16-digit card | Order confirmed with `ORD-*` ID and accurate total | `test_checkout_valid_order` |
| TC-CHK-02 | Checkout | Negative | Invalid ZIP, card length, expiry month (`13/28`), or CVV | Specific field validation error displayed | `test_checkout_negative_payment_and_shipping` |
| TC-CHK-03 | Checkout | Negative | Unauthenticated user accesses `/checkout` | Redirected to `/login` | `test_checkout_requires_authentication` |
| TC-CHK-04 | Checkout | Boundary | ZIP 4, 5, 6, 7 digits; CVV 3 and 4 digits | 5-6 digit ZIP & 3-4 digit CVV succeed; 4/7 digit ZIP fail | `test_checkout_zip_and_cvv_boundaries` |
| TC-E2E-01 | E2E Regression | Positive | Full journey: Register -> Login -> Search -> Cart -> Checkout | Order confirmed end-to-end | `test_full_ecommerce_e2e_journey` |
