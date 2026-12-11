# E-Commerce Web Application – Automation Testing

Automated end-to-end UI testing framework for an E-Commerce web application built with **Python**, **Selenium WebDriver**, **Pytest**, **Page Object Model (POM)**, and **GitHub Actions** CI/CD.

## Key Features
- **Functional Test Coverage (Positive, Negative, Boundary):**
  - User Registration (`tests/test_registration.py`)
  - Authentication & Account Lockout (`tests/test_authentication.py`)
  - Product Search & Category Filtering (`tests/test_product_search.py`)
  - Shopping Cart & Stock Boundaries (`tests/test_shopping_cart.py`)
  - Checkout & Payment Validation (`tests/test_checkout.py`)
  - End-to-End Regression Journey (`tests/test_e2e_regression.py`)
- **Page Object Model (POM):** Reusable page abstractions under `pages/` (`BasePage`, `RegisterPage`, `LoginPage`, `CatalogPage`, `CartPage`, `CheckoutPage`).
- **Pytest Fixtures & Markers:** Live ephemeral Flask test server fixture (`app_url`), headless Chrome WebDriver fixture (`driver`), authenticated session fixture (`authenticated_driver`), and automatic screenshot capture on failure.
- **Defect Documentation & CI/CD:** Structured test scenarios (`docs/test_scenarios.md`), defect reports (`docs/defect_reports.md`), and GitHub Actions workflow (`.github/workflows/ci.yml`) publishing HTML & JUnit test reports.

## Project Structure
```text
├── .github/workflows/ci.yml
├── app/server.py
├── docs/
│   ├── defect_reports.md
│   └── test_scenarios.md
├── pages/
│   ├── base_page.py
│   ├── cart_page.py
│   ├── catalog_page.py
│   ├── checkout_page.py
│   ├── login_page.py
│   └── register_page.py
├── tests/
│   ├── conftest.py
│   ├── test_authentication.py
│   ├── test_checkout.py
│   ├── test_e2e_regression.py
│   ├── test_product_search.py
│   ├── test_registration.py
│   └── test_shopping_cart.py
├── pytest.ini
└── requirements.txt
```

## Running Locally
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run full regression suite with HTML report
pytest -m regression --html=reports/pytest_report.html --self-contained-html

# Run smoke suite only
pytest -m smoke
```
