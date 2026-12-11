"""Page Object for User Login / Authentication page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-btn")
    ERROR_MSG = (By.ID, "error-message")
    SUCCESS_MSG = (By.ID, "success-message")
    NAV_USER = (By.ID, "nav-user")
    NAV_LOGOUT = (By.ID, "nav-logout")

    def open_page(self) -> None:
        self.open("/login")

    def login(self, email: str, password: str) -> None:
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BTN)
        self.find_visible((By.CSS_SELECTOR, "#nav-user, #error-message"))

    def logout(self) -> None:
        self.click(self.NAV_LOGOUT)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_MSG)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.NAV_USER)
