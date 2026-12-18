from typing import Self

from playwright.sync_api import Page


class BasePage:
    """Shared navigation for all page objects.

    Elements are located with ``get_by_test_id``; the suite maps it to
    SauceDemo's ``data-test`` attribute once per session in ``conftest.py``.
    """

    path = "/"

    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self) -> Self:
        self.page.goto(f"{self.base_url}{self.path}", wait_until="domcontentloaded")
        return self
