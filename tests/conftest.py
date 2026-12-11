"""Pytest fixtures for live E-Commerce server, Selenium WebDriver, and failure screenshots."""

import os
import threading
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from werkzeug.serving import make_server

from app.server import create_app
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def app_url():
    """Start the E-Commerce Flask application on an ephemeral local port."""
    app = create_app()
    server = make_server("127.0.0.1", 0, app)
    port = server.server_port
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}"
    server.shutdown()


@pytest.fixture(scope="function")
def driver(request):
    """Provide a clean headless Chrome WebDriver per test and capture screenshot on failure."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")

    web_driver = webdriver.Chrome(options=options)
    web_driver.implicitly_wait(2)
    yield web_driver

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        os.makedirs("screenshots", exist_ok=True)
        safe_name = request.node.name.replace("/", "_").replace(":", "_")
        web_driver.save_screenshot(os.path.join("screenshots", f"{safe_name}.png"))

    web_driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach test phase outcome to the Pytest node for screenshot-on-failure."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


@pytest.fixture(scope="function")
def authenticated_driver(driver, app_url):
    """Provide a WebDriver session already logged in as the demo user."""
    login_page = LoginPage(driver, app_url)
    login_page.open_page()
    login_page.login("demo@shopqa.test", "DemoPass123!")
    assert login_page.is_logged_in(), "Demo user login fixture failed"
    return driver
