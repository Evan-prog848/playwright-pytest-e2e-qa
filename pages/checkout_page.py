import re

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = '[data-test="firstName"]'
    LAST_NAME = '[data-test="lastName"]'
    POSTAL_CODE = '[data-test="postalCode"]'
    CONTINUE_BUTTON = '[data-test="continue"]'
    ERROR_MESSAGE = '[data-test="error"]'
    SUBTOTAL = '[data-test="subtotal-label"]'
    TAX = '[data-test="tax-label"]'
    TOTAL = '[data-test="total-label"]'
    FINISH_BUTTON = '[data-test="finish"]'
    COMPLETE_HEADER = '[data-test="complete-header"]'
    COMPLETE_TEXT = '[data-test="complete-text"]'

    def submit_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        self.page.locator(self.FIRST_NAME).fill(first_name)
        self.page.locator(self.LAST_NAME).fill(last_name)
        self.page.locator(self.POSTAL_CODE).fill(postal_code)
        self.page.locator(self.CONTINUE_BUTTON).click()

    def error_text(self) -> str:
        return self.page.locator(self.ERROR_MESSAGE).inner_text()

    def item_total(self) -> float:
        return self._money_from(self.SUBTOTAL)

    def tax(self) -> float:
        return self._money_from(self.TAX)

    def total(self) -> float:
        return self._money_from(self.TOTAL)

    def finish(self) -> None:
        self.page.locator(self.FINISH_BUTTON).click()

    def _money_from(self, selector: str) -> float:
        text = self.page.locator(selector).inner_text()
        match = re.search(r"\$(\d+(?:\.\d{2})?)", text)
        if not match:
            raise AssertionError(f"No currency amount found in: {text}")
        return float(match.group(1))
