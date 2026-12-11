"""Self-contained Flask E-Commerce Web Application for automated QA testing."""

import re
import uuid
from flask import Flask, redirect, render_template_string, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = "ecommerce-qa-automation-secret-key"

    # In-memory store reset per app instance
    users = {
        "demo@shopqa.test": {
            "username": "demouser",
            "email": "demo@shopqa.test",
            "password_hash": generate_password_hash("DemoPass123!"),
            "failed_attempts": 0,
            "locked": False,
        }
    }

    products = [
        {"id": 1, "name": "Wireless Mechanical Keyboard", "category": "Electronics", "price": 89.99, "stock": 10},
        {"id": 2, "name": "Ergonomic Gaming Mouse", "category": "Electronics", "price": 49.50, "stock": 5},
        {"id": 3, "name": "USB-C Multiport Hub", "category": "Accessories", "price": 34.00, "stock": 15},
        {"id": 4, "name": "Noise Cancelling Headphones", "category": "Audio", "price": 149.99, "stock": 3},
        {"id": 5, "name": "4K Webcam Pro", "category": "Electronics", "price": 119.00, "stock": 0},
        {"id": 6, "name": "Laptop Stand Aluminum", "category": "Accessories", "price": 29.99, "stock": 8},
    ]

    orders = {}

    BASE_CSS = """
    <style>
      body { font-family: Arial, sans-serif; margin: 0; background: #f5f7fa; color: #222; }
      header { background: #1e293b; color: #fff; padding: 14px 24px; display: flex; justify-content: space-between; align-items: center; }
      header a { color: #e2e8f0; text-decoration: none; margin-left: 16px; }
      main { max-width: 960px; margin: 24px auto; background: #fff; padding: 24px; border-radius: 8px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
      .alert-error { background: #fee2e2; color: #991b1b; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; }
      .alert-success { background: #dcfce7; color: #166534; padding: 10px 14px; border-radius: 6px; margin-bottom: 16px; }
      .form-group { margin-bottom: 14px; }
      label { display: block; font-weight: 600; margin-bottom: 4px; }
      input, select { width: 100%; max-width: 380px; padding: 8px 10px; border: 1px solid #cbd5e1; border-radius: 4px; box-sizing: border-box; }
      button { background: #2563eb; color: #fff; border: none; padding: 9px 16px; border-radius: 4px; cursor: pointer; }
      button:disabled { background: #94a3b8; cursor: not-allowed; }
      .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; margin-top: 16px; }
      .card { border: 1px solid #e2e8f0; border-radius: 6px; padding: 14px; }
      table { width: 100%; border-collapse: collapse; margin-top: 12px; }
      th, td { border-bottom: 1px solid #e2e8f0; padding: 10px; text-align: left; }
    </style>
    """

    def render_page(body_html: str, title: str = "ShopQA E-Commerce") -> str:
        user_email = session.get("user_email")
        cart_count = sum(session.get("cart", {}).values())
        nav = (
            f'<a href="{url_for("catalog")}" id="nav-catalog">Catalog</a>'
            f'<a href="{url_for("cart")}" id="nav-cart">Cart (<span id="cart-badge">{cart_count}</span>)</a>'
        )
        if user_email:
            username = users.get(user_email, {}).get("username", user_email)
            nav += (
                f'<span id="nav-user" style="margin-left:16px;">Hello, {username}</span>'
                f'<a href="{url_for("logout")}" id="nav-logout">Logout</a>'
            )
        else:
            nav += (
                f'<a href="{url_for("login")}" id="nav-login">Login</a>'
                f'<a href="{url_for("register")}" id="nav-register">Register</a>'
            )
        return f"<!DOCTYPE html><html><head><title>{title}</title>{BASE_CSS}</head><body><header><strong>ShopQA Store</strong><nav>{nav}</nav></header><main>{body_html}</main></body></html>"

    @app.route("/")
    def home():
        return redirect(url_for("catalog"))

    @app.route("/register", methods=["GET", "POST"])
    def register():
        error = None
        if request.method == "POST":
            username = request.form.get("username", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            confirm = request.form.get("confirm_password", "")

            if not username or not email or not password:
                error = "All fields are required."
            elif len(username) < 3 or len(username) > 20:
                error = "Username must be between 3 and 20 characters."
            elif not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
                error = "Invalid email format."
            elif email in users:
                error = "Email is already registered."
            elif len(password) < 8 or len(password) > 32:
                error = "Password must be between 8 and 32 characters."
            elif not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
                error = "Password must contain at least one letter and one number."
            elif password != confirm:
                error = "Passwords do not match."
            else:
                users[email] = {
                    "username": username,
                    "email": email,
                    "password_hash": generate_password_hash(password),
                    "failed_attempts": 0,
                    "locked": False,
                }
                session["flash_success"] = "Registration successful. Please log in."
                return redirect(url_for("login"))

        err_html = f'<div class="alert-error" id="error-message">{error}</div>' if error else ""
        body = f"""
        <h1>Create Account</h1>
        {err_html}
        <form method="post" id="register-form" novalidate>
          <div class="form-group"><label for="username">Username</label><input id="username" name="username" type="text"></div>
          <div class="form-group"><label for="email">Email</label><input id="email" name="email" type="email"></div>
          <div class="form-group"><label for="password">Password</label><input id="password" name="password" type="password"></div>
          <div class="form-group"><label for="confirm_password">Confirm Password</label><input id="confirm_password" name="confirm_password" type="password"></div>
          <button type="submit" id="register-btn">Register</button>
        </form>
        """
        return render_page(body, "Register - ShopQA")

    @app.route("/login", methods=["GET", "POST"])
    def login():
        error = None
        success = session.pop("flash_success", None)
        if request.method == "POST":
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            if not email or not password:
                error = "Email and password are required."
            elif email not in users:
                error = "Invalid email or password."
            else:
                user = users[email]
                if user["locked"]:
                    error = "Account is locked due to too many failed attempts."
                elif not check_password_hash(user["password_hash"], password):
                    user["failed_attempts"] += 1
                    if user["failed_attempts"] >= 5:
                        user["locked"] = True
                        error = "Account is locked due to too many failed attempts."
                    else:
                        error = "Invalid email or password."
                else:
                    user["failed_attempts"] = 0
                    session["user_email"] = email
                    return redirect(url_for("catalog"))

        msg_html = ""
        if success:
            msg_html += f'<div class="alert-success" id="success-message">{success}</div>'
        if error:
            msg_html += f'<div class="alert-error" id="error-message">{error}</div>'

        body = f"""
        <h1>Sign In</h1>
        {msg_html}
        <form method="post" id="login-form" novalidate>
          <div class="form-group"><label for="email">Email</label><input id="email" name="email" type="email"></div>
          <div class="form-group"><label for="password">Password</label><input id="password" name="password" type="password"></div>
          <button type="submit" id="login-btn">Login</button>
        </form>
        """
        return render_page(body, "Login - ShopQA")

    @app.route("/logout")
    def logout():
        session.pop("user_email", None)
        session["flash_success"] = "You have been logged out."
        return redirect(url_for("login"))

    @app.route("/catalog")
    def catalog():
        query = request.args.get("q", "").strip()
        category = request.args.get("category", "All").strip()
        error = session.pop("flash_error", None)
        success = session.pop("flash_success", None)

        if len(query) > 100:
            error = "Search query cannot exceed 100 characters."
            filtered = []
        else:
            filtered = [
                p for p in products
                if (not query or query.lower() in p["name"].lower())
                and (category == "All" or p["category"] == category)
            ]

        msg_html = ""
        if error:
            msg_html += f'<div class="alert-error" id="error-message">{error}</div>'
        if success:
            msg_html += f'<div class="alert-success" id="success-message">{success}</div>'

        cards = ""
        for p in filtered:
            disabled = "disabled" if p["stock"] == 0 else ""
            stock_label = f"In Stock ({p['stock']})" if p["stock"] > 0 else "Out of Stock"
            cards += f"""
            <div class="card product-card" data-product-id="{p['id']}">
              <h3 class="product-name">{p['name']}</h3>
              <p class="product-category">{p['category']}</p>
              <p class="product-price">${p['price']:.2f}</p>
              <p class="product-stock">{stock_label}</p>
              <form method="post" action="{url_for('add_to_cart')}">
                <input type="hidden" name="product_id" value="{p['id']}">
                <input type="number" name="quantity" value="1" min="1" max="{max(p['stock'], 1)}" class="qty-input" style="width:70px;display:inline-block;">
                <button type="submit" class="add-to-cart-btn" {disabled}>Add to Cart</button>
              </form>
            </div>
            """

        if not cards and not error:
            cards = '<p id="no-results">No products found matching your criteria.</p>'

        categories = ["All", "Electronics", "Accessories", "Audio"]
        opts = "".join(
            f'<option value="{c}" {"selected" if c == category else ""}>{c}</option>'
            for c in categories
        )

        body = f"""
        <h1>Product Catalog</h1>
        {msg_html}
        <form method="get" action="{url_for('catalog')}" id="search-form" style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
          <input id="search-input" name="q" type="text" placeholder="Search products..." value="{query}" style="max-width:280px;">
          <select id="category-filter" name="category" style="max-width:180px;">{opts}</select>
          <button type="submit" id="search-btn">Search</button>
        </form>
        <div class="grid" id="product-grid">{cards}</div>
        """
        return render_page(body, "Catalog - ShopQA")

    @app.route("/cart/add", methods=["POST"])
    def add_to_cart():
        pid = request.form.get("product_id", "")
        qty_raw = request.form.get("quantity", "1")
        try:
            pid_int = int(pid)
            qty = int(qty_raw)
        except ValueError:
            session["flash_error"] = "Invalid product or quantity."
            return redirect(url_for("catalog"))

        product = next((p for p in products if p["id"] == pid_int), None)
        if not product:
            session["flash_error"] = "Product not found."
            return redirect(url_for("catalog"))
        if product["stock"] == 0:
            session["flash_error"] = "Product is out of stock."
            return redirect(url_for("catalog"))
        if qty < 1:
            session["flash_error"] = "Quantity must be at least 1."
            return redirect(url_for("catalog"))

        cart_data = session.get("cart", {})
        current_qty = cart_data.get(str(pid_int), 0)
        if current_qty + qty > product["stock"]:
            session["flash_error"] = f"Requested quantity exceeds available stock ({product['stock']})."
            return redirect(url_for("catalog"))

        cart_data[str(pid_int)] = current_qty + qty
        session["cart"] = cart_data
        session["flash_success"] = f"Added {product['name']} to cart."
        return redirect(url_for("catalog"))

    @app.route("/cart")
    def cart():
        cart_data = session.get("cart", {})
        error = session.pop("flash_error", None)
        success = session.pop("flash_success", None)

        msg_html = ""
        if error:
            msg_html += f'<div class="alert-error" id="error-message">{error}</div>'
        if success:
            msg_html += f'<div class="alert-success" id="success-message">{success}</div>'

        rows = ""
        total = 0.0
        for pid_str, qty in cart_data.items():
            product = next((p for p in products if p["id"] == int(pid_str)), None)
            if not product:
                continue
            subtotal = product["price"] * qty
            total += subtotal
            rows += f"""
            <tr class="cart-item" data-product-id="{product['id']}">
              <td class="item-name">{product['name']}</td>
              <td class="item-price">${product['price']:.2f}</td>
              <td>
                <form method="post" action="{url_for('update_cart')}" style="display:inline-flex;gap:6px;">
                  <input type="hidden" name="product_id" value="{product['id']}">
                  <input type="number" name="quantity" value="{qty}" class="cart-qty-input" style="width:65px;">
                  <button type="submit" class="update-qty-btn">Update</button>
                </form>
              </td>
              <td class="item-subtotal">${subtotal:.2f}</td>
              <td>
                <form method="post" action="{url_for('remove_from_cart')}">
                  <input type="hidden" name="product_id" value="{product['id']}">
                  <button type="submit" class="remove-item-btn" style="background:#dc2626;">Remove</button>
                </form>
              </td>
            </tr>
            """

        if not rows:
            content = '<p id="empty-cart-msg">Your shopping cart is empty.</p>'
        else:
            content = f"""
            <table id="cart-table">
              <thead><tr><th>Product</th><th>Price</th><th>Quantity</th><th>Subtotal</th><th>Action</th></tr></thead>
              <tbody>{rows}</tbody>
            </table>
            <p><strong>Total: <span id="cart-total">${total:.2f}</span></strong></p>
            <a href="{url_for('checkout')}"><button type="button" id="proceed-checkout-btn">Proceed to Checkout</button></a>
            """

        return render_page(f"<h1>Shopping Cart</h1>{msg_html}{content}", "Cart - ShopQA")

    @app.route("/cart/update", methods=["POST"])
    def update_cart():
        pid = request.form.get("product_id", "")
        qty_raw = request.form.get("quantity", "0")
        try:
            pid_int = int(pid)
            qty = int(qty_raw)
        except ValueError:
            session["flash_error"] = "Invalid quantity."
            return redirect(url_for("cart"))

        product = next((p for p in products if p["id"] == pid_int), None)
        if not product:
            session["flash_error"] = "Product not found."
            return redirect(url_for("cart"))

        cart_data = session.get("cart", {})
        if qty <= 0:
            cart_data.pop(str(pid_int), None)
            session["cart"] = cart_data
            session["flash_success"] = "Item removed from cart."
        elif qty > product["stock"]:
            session["flash_error"] = f"Requested quantity exceeds available stock ({product['stock']})."
        else:
            cart_data[str(pid_int)] = qty
            session["cart"] = cart_data
            session["flash_success"] = "Cart updated."
        return redirect(url_for("cart"))

    @app.route("/cart/remove", methods=["POST"])
    def remove_from_cart():
        pid = request.form.get("product_id", "")
        cart_data = session.get("cart", {})
        cart_data.pop(str(pid), None)
        session["cart"] = cart_data
        session["flash_success"] = "Item removed from cart."
        return redirect(url_for("cart"))

    @app.route("/checkout", methods=["GET", "POST"])
    def checkout():
        if not session.get("user_email"):
            session["flash_error"] = "Please log in to complete checkout."
            return redirect(url_for("login"))

        cart_data = session.get("cart", {})
        if not cart_data:
            session["flash_error"] = "Your cart is empty."
            return redirect(url_for("cart"))

        error = None
        if request.method == "POST":
            full_name = request.form.get("full_name", "").strip()
            address = request.form.get("address", "").strip()
            zip_code = request.form.get("zip_code", "").strip()
            card_number = request.form.get("card_number", "").replace(" ", "").strip()
            expiry = request.form.get("expiry", "").strip()
            cvv = request.form.get("cvv", "").strip()

            if not all([full_name, address, zip_code, card_number, expiry, cvv]):
                error = "All shipping and payment fields are required."
            elif not re.match(r"^\d{5,6}$", zip_code):
                error = "ZIP code must be 5 or 6 digits."
            elif not re.match(r"^\d{16}$", card_number):
                error = "Card number must be 16 digits."
            elif not re.match(r"^(0[1-9]|1[0-2])/\d{2}$", expiry):
                error = "Expiry must be in MM/YY format."
            elif not re.match(r"^\d{3,4}$", cvv):
                error = "CVV must be 3 or 4 digits."
            else:
                order_id = f"ORD-{uuid.uuid4().hex[:8].upper()}"
                total = sum(
                    next(p["price"] for p in products if p["id"] == int(pid)) * qty
                    for pid, qty in cart_data.items()
                )
                orders[order_id] = {"order_id": order_id, "total": total, "user": session["user_email"]}
                session["cart"] = {}
                return render_page(
                    f"""
                    <h1 id="order-confirmation-heading">Order Confirmed</h1>
                    <div class="alert-success" id="order-success-msg">Thank you, {full_name}! Your order <strong id="order-id">{order_id}</strong> has been placed.</div>
                    <p>Total Charged: <strong id="order-total">${total:.2f}</strong></p>
                    <a href="{url_for('catalog')}" id="continue-shopping-link">Continue Shopping</a>
                    """,
                    "Order Confirmed - ShopQA",
                )

        err_html = f'<div class="alert-error" id="error-message">{error}</div>' if error else ""
        body = f"""
        <h1>Checkout</h1>
        {err_html}
        <form method="post" id="checkout-form" novalidate>
          <div class="form-group"><label for="full_name">Full Name</label><input id="full_name" name="full_name" type="text"></div>
          <div class="form-group"><label for="address">Shipping Address</label><input id="address" name="address" type="text"></div>
          <div class="form-group"><label for="zip_code">ZIP Code</label><input id="zip_code" name="zip_code" type="text"></div>
          <div class="form-group"><label for="card_number">Card Number (16 digits)</label><input id="card_number" name="card_number" type="text"></div>
          <div class="form-group"><label for="expiry">Expiry (MM/YY)</label><input id="expiry" name="expiry" type="text"></div>
          <div class="form-group"><label for="cvv">CVV</label><input id="cvv" name="cvv" type="text"></div>
          <button type="submit" id="place-order-btn">Place Order</button>
        </form>
        """
        return render_page(body, "Checkout - ShopQA")

    return app


if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000, debug=False)
