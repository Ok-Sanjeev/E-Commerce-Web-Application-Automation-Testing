"""Page Object for Checkout and Order Confirmation page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FULL_NAME_INPUT = (By.ID, "full_name")
    ADDRESS_INPUT = (By.ID, "address")
    ZIP_CODE_INPUT = (By.ID, "zip_code")
    CARD_NUMBER_INPUT = (By.ID, "card_number")
    EXPIRY_INPUT = (By.ID, "expiry")
    CVV_INPUT = (By.ID, "cvv")
    PLACE_ORDER_BTN = (By.ID, "place-order-btn")
    ERROR_MSG = (By.ID, "error-message")
    ORDER_HEADING = (By.ID, "order-confirmation-heading")
    ORDER_ID = (By.ID, "order-id")
    ORDER_TOTAL = (By.ID, "order-total")

    def open_page(self) -> None:
        self.open("/checkout")

    def submit_order(
        self,
        full_name: str,
        address: str,
        zip_code: str,
        card_number: str,
        expiry: str,
        cvv: str,
    ) -> None:
        self.type_text(self.FULL_NAME_INPUT, full_name)
        self.type_text(self.ADDRESS_INPUT, address)
        self.type_text(self.ZIP_CODE_INPUT, zip_code)
        self.type_text(self.CARD_NUMBER_INPUT, card_number)
        self.type_text(self.EXPIRY_INPUT, expiry)
        self.type_text(self.CVV_INPUT, cvv)
        self.click(self.PLACE_ORDER_BTN)
        self.find_visible((By.CSS_SELECTOR, "#order-confirmation-heading, #error-message"))

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def is_order_confirmed(self) -> bool:
        return self.is_visible(self.ORDER_HEADING)

    def get_order_id(self) -> str:
        return self.get_text(self.ORDER_ID)

    def get_order_total(self) -> str:
        return self.get_text(self.ORDER_TOTAL)
