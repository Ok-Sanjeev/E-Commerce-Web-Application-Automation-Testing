"""Page Object for User Registration page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    USERNAME_INPUT = (By.ID, "username")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    CONFIRM_PASSWORD_INPUT = (By.ID, "confirm_password")
    SUBMIT_BTN = (By.ID, "register-btn")
    ERROR_MSG = (By.ID, "error-message")

    def open_page(self) -> None:
        self.open("/register")

    def register(self, username: str, email: str, password: str, confirm_password: str | None = None) -> None:
        if confirm_password is None:
            confirm_password = password
        self.type_text(self.USERNAME_INPUT, username)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.type_text(self.CONFIRM_PASSWORD_INPUT, confirm_password)
        self.click(self.SUBMIT_BTN)
        self.find_visible((By.CSS_SELECTOR, "#success-message, #error-message"))

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)
