"""Page Object for Product Catalog and Search page."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CatalogPage(BasePage):
    SEARCH_INPUT = (By.ID, "search-input")
    CATEGORY_FILTER = (By.ID, "category-filter")
    SEARCH_BTN = (By.ID, "search-btn")
    PRODUCT_GRID = (By.ID, "product-grid")
    PRODUCT_CARDS = (By.CSS_SELECTOR, ".product-card")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".product-name")
    NO_RESULTS = (By.ID, "no-results")
    CART_BADGE = (By.ID, "cart-badge")
    ERROR_MSG = (By.ID, "error-message")
    SUCCESS_MSG = (By.ID, "success-message")

    def open_page(self) -> None:
        self.open("/catalog")

    def search(self, query: str = "", category: str = "All") -> None:
        old_grid = self.find(self.PRODUCT_GRID)
        self.type_text(self.SEARCH_INPUT, query)
        self.select_by_value(self.CATEGORY_FILTER, category)
        self.click(self.SEARCH_BTN)
        self.wait.until(EC.staleness_of(old_grid))
        self.find_visible(self.PRODUCT_GRID)

    def get_product_names(self) -> list[str]:
        return [el.text.strip() for el in self.find_all(self.PRODUCT_NAMES)]

    def add_product_to_cart(self, product_id: int, quantity: int = 1) -> None:
        card = self.find((By.CSS_SELECTOR, f'.product-card[data-product-id="{product_id}"]'))
        qty_input = card.find_element(By.CSS_SELECTOR, ".qty-input")
        qty_input.clear()
        qty_input.send_keys(str(quantity))
        card.find_element(By.CSS_SELECTOR, ".add-to-cart-btn").click()
        self.find_visible((By.CSS_SELECTOR, "#success-message, #error-message"))

    def is_add_to_cart_enabled(self, product_id: int) -> bool:
        card = self.find((By.CSS_SELECTOR, f'.product-card[data-product-id="{product_id}"]'))
        return card.find_element(By.CSS_SELECTOR, ".add-to-cart-btn").is_enabled()

    def get_cart_badge_count(self) -> int:
        return int(self.get_text(self.CART_BADGE))

    def has_no_results(self) -> bool:
        return self.is_visible(self.NO_RESULTS)

    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MSG)

    def get_success_message(self) -> str:
        return self.get_text(self.SUCCESS_MSG)
