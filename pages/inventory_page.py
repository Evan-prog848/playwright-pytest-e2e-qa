from pages.base_page import BasePage


class InventoryPage(BasePage):
    INVENTORY_ITEM = '[data-test="inventory-item"]'
    PRODUCT_NAME = '[data-test="inventory-item-name"]'
    PRODUCT_PRICE = '[data-test="inventory-item-price"]'
    SORT_SELECT = '[data-test="product-sort-container"]'
    CART_LINK = '[data-test="shopping-cart-link"]'
    CART_BADGE = '[data-test="shopping-cart-badge"]'

    def product_names(self) -> list[str]:
        return self.page.locator(self.PRODUCT_NAME).all_inner_texts()

    def product_prices(self) -> list[float]:
        prices = self.page.locator(self.PRODUCT_PRICE).all_inner_texts()
        return [float(price.replace("$", "")) for price in prices]

    def sort_by(self, value: str) -> None:
        self.page.locator(self.SORT_SELECT).select_option(value)

    def add_product(self, product_slug: str) -> None:
        self.page.locator(
            f'[data-test="add-to-cart-{product_slug}"]'
        ).click()

    def remove_product(self, product_slug: str) -> None:
        self.page.locator(f'[data-test="remove-{product_slug}"]').click()

    def cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        badge_count = badge.count()
        if badge_count == 0:
            return 0
        if badge_count != 1:
            raise AssertionError(
                f"Expected at most one cart badge, found {badge_count}"
            )
        return int(badge.inner_text())

    def open_cart(self) -> None:
        self.page.locator(self.CART_LINK).click()
