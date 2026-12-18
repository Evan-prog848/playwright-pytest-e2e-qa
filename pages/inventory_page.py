from playwright.sync_api import Locator, Page, expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from pages.base_page import BasePage


class InventoryPage(BasePage):
    path = "/inventory.html"

    def __init__(self, page: Page, base_url: str) -> None:
        super().__init__(page, base_url)
        self.title = page.get_by_test_id("title")
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.images = page.locator(".inventory_item_img img")
        self.sort_select = page.get_by_test_id("product-sort-container")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")

    def add_button(self, product_slug: str) -> Locator:
        return self.page.get_by_test_id(f"add-to-cart-{product_slug}")

    def remove_button(self, product_slug: str) -> Locator:
        return self.page.get_by_test_id(f"remove-{product_slug}")

    def add(self, product_slug: str) -> None:
        self.add_button(product_slug).click()

    def remove(self, product_slug: str) -> None:
        self.remove_button(product_slug).click()

    def sort_by(self, option: str) -> None:
        self.sort_select.select_option(option)

    def product_names(self) -> list[str]:
        return self.names.all_inner_texts()

    def product_prices(self) -> list[float]:
        return [float(text.replace("$", "")) for text in self.prices.all_inner_texts()]

    def image_sources(self) -> list[str | None]:
        return [img.get_attribute("src") for img in self.images.all()]

    def expect_cart_count(self, count: int) -> None:
        """Wait for the cart badge instead of reading it once, to avoid races."""
        if count == 0:
            expect(self.cart_badge).to_have_count(0)
        else:
            expect(self.cart_badge).to_have_text(str(count))

    def open_cart(self) -> None:
        self.cart_link.click()

    def open_menu(self) -> None:
        # In CI, WebKit on Linux sometimes drops the first click on the menu
        # button because the page has rendered before the menu's click handler
        # is attached. Click again only if the menu has not opened.
        for _ in range(3):
            self.menu_button.click()
            try:
                self.logout_link.wait_for(state="visible", timeout=2_000)
                return
            except PlaywrightTimeoutError:
                continue
        expect(self.logout_link).to_be_visible()

    def logout(self) -> None:
        self.open_menu()
        self.logout_link.click()
