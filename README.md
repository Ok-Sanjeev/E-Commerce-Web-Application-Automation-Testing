# E-Commerce Web Application – Automation Testing

[![E-Commerce Selenium Pytest CI](https://github.com/Ok-Sanjeev/E-Commerce-Web-Application-Automation-Testing/actions/workflows/ci.yml/badge.svg)](https://github.com/Ok-Sanjeev/E-Commerce-Web-Application-Automation-Testing/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.27-green)
![Pytest](https://img.shields.io/badge/Pytest-8.3-orange)

An end-to-end **UI Test Automation Framework** built with **Python**, **Selenium WebDriver**, **Pytest**, **Page Object Model (POM)**, and **GitHub Actions CI/CD**. It validates an E-Commerce web application across user registration, authentication, product search, shopping cart, and checkout workflows using positive, negative, and boundary test conditions.

---

## Architecture & How It Works

1. **Self-Contained Target Application (`app/server.py`):**
   - A local Flask E-Commerce web application is started automatically on an ephemeral port by a session-scoped Pytest fixture (`app_url`).
   - Supports user registration, login/logout with 5-attempt account lockout, product catalog search & category filtering, stock-aware shopping cart management, and validated checkout.
2. **Page Object Model (`pages/`):**
   - Separates UI locators and browser interactions from test assertions.
   - `BasePage` provides explicit `WebDriverWait` helpers (`find`, `find_visible`, `click`, `type_text`, `select_by_value`) and a staleness-safe `click_and_wait_reload()` helper to prevent DOM-reload race conditions.
3. **Pytest Test Suites (`tests/`):**
   - Organized by workflow and tagged with Pytest markers (`smoke`, `regression`, `positive`, `negative`, `boundary`).
   - Captures automatic failure screenshots (`screenshots/`) via `pytest_runtest_makereport` and generates self-contained HTML + JUnit XML reports.
4. **CI/CD Pipeline (`.github/workflows/ci.yml`):**
   - Runs the full 40-test regression suite in headless Chrome on every push/PR to `main` and uploads test reports as workflow artifacts (`40 passed` verified on GitHub Actions).

---

## Test Coverage Matrix

| Workflow | Test File | Positive | Negative | Boundary |
|---|---|---|---|---|
| User Registration | `tests/test_registration.py` | Valid registration | Empty fields, bad email, duplicate email, weak/mismatched password | Username (2, 3, 20, 21 chars), Password (7, 8, 32, 33 chars) |
| Authentication | `tests/test_authentication.py` | Login & logout | Missing fields, wrong password, unknown email | 5 consecutive failed logins trigger account lockout |
| Product Search | `tests/test_product_search.py` | Keyword + category filter, partial match | Unknown query, special chars, SQLi-like string | Empty query (all items), 100-char (max), 101-char (rejected) |
| Shopping Cart | `tests/test_shopping_cart.py` | Add, update quantity, subtotal/total, remove | Out-of-stock item button disabled | Max stock (`3`), over-stock (`4` rejected), `0` removes item |
| Checkout | `tests/test_checkout.py` | Valid order & `ORD-*` confirmation | Invalid ZIP/card/expiry/CVV, unauthenticated redirect | 5/6-digit ZIP, 3/4-digit CVV, out-of-range ZIP |
| E2E Regression | `tests/test_e2e_regression.py` | Register → Login → Search → Cart → Checkout | — | — |

---

## Project Structure

```text
├── .github/workflows/ci.yml        # GitHub Actions CI/CD workflow
├── app/
│   └── server.py                   # Self-contained Flask E-Commerce web app
├── docs/
│   ├── test_scenarios.md           # Functional test scenarios & traceability matrix
│   └── defect_reports.md           # Documented defects (steps, expected vs actual)
├── pages/
│   ├── base_page.py                # Shared Selenium waits & staleness-safe reload helper
│   ├── register_page.py            # Registration page object
│   ├── login_page.py               # Authentication page object
│   ├── catalog_page.py             # Catalog & search page object
│   ├── cart_page.py                # Shopping cart page object
│   └── checkout_page.py            # Checkout & confirmation page object
├── tests/
│   ├── conftest.py                 # Live server, headless Chrome & screenshot fixtures
│   ├── test_registration.py
│   ├── test_authentication.py
│   ├── test_product_search.py
│   ├── test_shopping_cart.py
│   ├── test_checkout.py
│   └── test_e2e_regression.py
├── pytest.ini
└── requirements.txt
```

---

## Running Locally

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full regression suite with an HTML report
pytest -m regression --html=reports/pytest_report.html --self-contained-html

# 4. Run smoke tests only
pytest -m smoke
```

## Documentation
- **Test Scenarios & Cases:** [`docs/test_scenarios.md`](docs/test_scenarios.md)
- **Defect Reports:** [`docs/defect_reports.md`](docs/defect_reports.md)
