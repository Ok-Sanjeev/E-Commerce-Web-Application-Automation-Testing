"""Base Page Object with reusable Selenium explicit waits and interactions."""

from selenium.common.exceptions import StaleElementReferenceException, TimeoutException, WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


class BasePage:
    """Base class for all Page Objects."""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 10) -> None:
        self.driver = driver
        self.base_url = base_url.rstrip("/")
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str = "/") -> None:
        self.driver.get(f"{self.base_url}{path}")

    def find(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        return self.driver.find_elements(*locator)

    def click(self, locator: tuple[str, str]) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def click_and_wait_reload(self, click_locator: tuple[str, str], result_locator: tuple[str, str], check_visible: bool = True) -> None:
        """Click an element that triggers navigation/reload, wait for the old element to go stale, then wait for result."""
        trigger = self.wait.until(EC.element_to_be_clickable(click_locator))
        trigger.click()

        def _is_stale(_):
            try:
                trigger.is_enabled()
                return False
            except (StaleElementReferenceException, WebDriverException):
                return True

        self.wait.until(_is_stale)
        if check_visible:
            self.find_visible(result_locator)
        else:
            self.find(result_locator)

    def type_text(self, locator: tuple[str, str], text: str, clear: bool = True) -> None:
        element = self.find_visible(locator)
        if clear:
            element.clear()
        element.send_keys(text)

    def select_by_value(self, locator: tuple[str, str], value: str) -> None:
        element = self.find_visible(locator)
        Select(element).select_by_value(value)

    def get_text(self, locator: tuple[str, str]) -> str:
        return self.find_visible(locator).text.strip()

    def is_visible(self, locator: tuple[str, str], timeout: int = 3) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @property
    def current_url(self) -> str:
        return self.driver.current_url
