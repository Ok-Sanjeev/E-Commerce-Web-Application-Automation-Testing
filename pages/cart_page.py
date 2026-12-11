"""Page Object for Shopping Cart page."""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, ".cart-item")
    CART_TOTAL = (By.ID, "cart-total")
    EMPTY_CART_MSG = (By.ID, "empty-cart-msg")
    PROCEED_CHECKOUT_BTN = (By.ID, "proceed-checkout-btn")
    ERROR_MSG = (By.ID, "error-message")
    SUCCESS_MSG = (By.ID, "success-message")

    def open_page(self) -> None:
        self.open("/cart")

    def get_item_count(self) -> int:
        return len(self.find_all(self.CART_ITEMS))

    def get_total(self) -> str:
        return self.get_text(self.CART_TOTAL)

    def update_quantity(self, product_id: int, quantity: int) -> None:
        row = self.find((By.CSS_SELECTOR, f'.cart-item[data-product-id="{product_id}"]'))
        qty_input = row.find_element(By.CSS_SELECTOR, ".cart-qty-input")
        qty_input.clear()
        qty_input.send_keys(str(quantity))
        row.find_element(By.CSS_SELECTOR, ".update-qty-btn").click()
        self.find_visible((By.CSS_SELECTOR, "#success-message, #error-message"))

    def remove_item(self, product_id: int) -> None:
        row = self.find((By.CSS_SELECTOR, f'.cart-item[data-product-id="{product_id}"]'))
        row.find_element(By.CSS_SELECTOR, ".remove-item-btn").click()
        self.find_visible((By.CSS_SELECTOR, "#success-message, #empty-cart-msg"))

    def proceed_to_checkout(self) -> None:
        self.click(self.PROCEED_CHECKOUT_BTN)

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART_MSG)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_MSG)
