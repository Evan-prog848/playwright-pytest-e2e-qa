import re

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage

MONEY = re.compile(r"\$(\d+(?:\.\d{2})?)")


class CheckoutPage(BasePage):
    """Checkout step one (customer details), step two (overview) and completion."""

    path = "/checkout-step-one.html"

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.first_name = page.get_by_test_id("firstName")
        self.last_name = page.get_by_test_id("lastName")
        self.postal_code = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")
        self.error = page.get_by_test_id("error")
        self.item_prices = page.get_by_test_id("inventory-item-price")
        self.subtotal = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.finish_button = page.get_by_test_id("finish")
        self.complete_header = page.get_by_test_id("complete-header")
        self.complete_text = page.get_by_test_id("complete-text")

    def submit_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()

    def finish(self) -> None:
        self.finish_button.click()

    def amount(self, label: Locator) -> float:
        text = label.inner_text()
        match = MONEY.search(text)
        if not match:
            raise AssertionError(f"No currency amount found in: {text!r}")
        return float(match.group(1))

    def listed_item_prices(self) -> list[float]:
        return [
            float(text.replace("$", "")) for text in self.item_prices.all_inner_texts()
        ]
