from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAME = '[data-test="inventory-item-name"]'
    CHECKOUT_BUTTON = '[data-test="checkout"]'
    CONTINUE_SHOPPING_BUTTON = '[data-test="continue-shopping"]'

    def item_names(self) -> list[str]:
        return self.page.locator(self.ITEM_NAME).all_inner_texts()

    def remove_product(self, product_slug: str) -> None:
        self.page.locator(f'[data-test="remove-{product_slug}"]').click()

    def checkout(self) -> None:
        self.page.locator(self.CHECKOUT_BUTTON).click()

    def continue_shopping(self) -> None:
        self.page.locator(self.CONTINUE_SHOPPING_BUTTON).click()
