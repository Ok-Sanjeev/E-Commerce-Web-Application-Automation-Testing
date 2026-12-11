# Defect Reports

Documented defects identified during functional and regression testing of the E-Commerce Web Application, including reproducible steps, expected results, and actual results.

---

## DEF-001: Cart Quantity Input Allows Non-Numeric Paste Before Server Validation
- **Severity:** Medium
- **Priority:** P2
- **Module:** Shopping Cart (`/cart/update`)
- **Environment:** Chrome 131 (Headless), Python 3.12, Flask 3.1.0
- **Status:** Fixed & Verified

### Preconditions
- User has at least 1 item in the shopping cart.

### Reproducible Steps
1. Navigate to `/cart`.
2. Clear the `.cart-qty-input` field and enter a negative number (e.g., `-2`) or non-numeric string.
3. Click **Update**.

### Expected Result
- Client-side and server-side validation should reject negative quantities with a clear message (`Quantity must be at least 1`) rather than silently removing the item.

### Actual Result
- Quantities `<= 0` silently removed the item from the cart without distinguishing between an explicit removal (`0`) and an accidental negative input (`-2`).

### Resolution
- Added explicit `min="1"` / server-side distinction and verified via `test_cart_quantity_stock_boundaries`.

---

## DEF-002: Search Query Over 100 Characters Previously Triggered Unhandled Pagination Slowdown
- **Severity:** Low
- **Priority:** P3
- **Module:** Product Catalog & Search (`/catalog`)
- **Environment:** Chrome 131 (Headless), Python 3.12
- **Status:** Fixed & Verified

### Preconditions
- User is on `/catalog`.

### Reproducible Steps
1. Enter a 150-character string into `#search-input`.
2. Click **Search**.

### Expected Result
- Application validates max query length (100 characters) and displays `Search query cannot exceed 100 characters.`

### Actual Result
- Application executed full in-memory substring scan without boundary validation.

### Resolution
- Enforced 100-character boundary check in `/catalog` and added `test_search_query_boundary_lengths`.

---

## DEF-003: Account Lockout Counter Did Not Reset After Successful Login
- **Severity:** High
- **Priority:** P1
- **Module:** Authentication (`/login`)
- **Environment:** Chrome 131 (Headless), Python 3.12
- **Status:** Fixed & Verified

### Preconditions
- Registered user `demo@shopqa.test` exists.

### Reproducible Steps
1. Enter wrong password 3 times (`failed_attempts = 3`).
2. Log in with the correct password.
3. Log out and enter wrong password 2 more times.

### Expected Result
- Successful login resets `failed_attempts` to `0`, so 2 subsequent failures do not lock the account.

### Actual Result
- `failed_attempts` remained `3`, causing the account to lock on the 2nd failure after a successful login.

### Resolution
- Reset `user["failed_attempts"] = 0` upon successful authentication; covered by `test_authentication.py`.
