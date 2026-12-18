import os
import re
import time
from collections.abc import Callable
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, Playwright, expect
from pytest_metadata.plugin import metadata_key

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from tests.data import PASSWORD, STANDARD_USER

DEFAULT_URL = "https://www.saucedemo.com"
INVENTORY_URL = re.compile(r".*/inventory\.html$")

# SauceDemo's session cookie lives for about ten minutes. A saved sign-in is
# reused for at most five, so long runs never hand a test an expired session.
AUTH_STATE_MAX_AGE_SECONDS = 300

# Opening a deep link such as /inventory.html goes through a client-side
# redirect (/?/inventory.html) on the external site. It is usually instant but
# occasionally takes several seconds, so waiting for the first render gets more
# room than an ordinary assertion.
PAGE_READY_TIMEOUT_MS = 15_000


@pytest.fixture(scope="session", autouse=True)
def test_id_attribute(playwright: Playwright) -> None:
    """Let ``get_by_test_id`` read SauceDemo's ``data-test`` attributes."""
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def app_url() -> str:
    return os.getenv("BASE_URL", DEFAULT_URL).rstrip("/")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict, pytestconfig) -> dict:
    args = {**browser_context_args, "locale": "en-US"}
    # A desktop viewport, unless --device asks for a phone or tablet.
    if not pytestconfig.getoption("--device"):
        args["viewport"] = {"width": 1440, "height": 900}
    return args


class SavedSignIn:
    """Signs in through the UI once, then reuses the browser storage state."""

    def __init__(self, browser: Browser, app_url: str, folder: Path) -> None:
        self._browser = browser
        self._app_url = app_url
        self._file = folder / "standard_user.json"
        self._saved_at = float("-inf")

    def storage_state(self) -> str:
        if time.monotonic() - self._saved_at > AUTH_STATE_MAX_AGE_SECONDS:
            context = self._browser.new_context(locale="en-US")
            try:
                page = context.new_page()
                LoginPage(page, self._app_url).open().login(STANDARD_USER, PASSWORD)
                expect(page).to_have_url(INVENTORY_URL, timeout=PAGE_READY_TIMEOUT_MS)
                context.storage_state(path=self._file)
            finally:
                context.close()
            self._saved_at = time.monotonic()
        return str(self._file)


@pytest.fixture(scope="session")
def saved_sign_in(
    browser: Browser, app_url: str, tmp_path_factory, test_id_attribute
) -> SavedSignIn:
    return SavedSignIn(browser, app_url, tmp_path_factory.mktemp("auth"))


@pytest.fixture
def login_page(page: Page, app_url: str) -> LoginPage:
    return LoginPage(page, app_url).open()


@pytest.fixture
def inventory_page(new_context, saved_sign_in: SavedSignIn, app_url: str):
    """The product page, already signed in as ``standard_user``.

    Each test still gets a fresh browser context, so carts never leak
    between tests; only the sign-in step is shared.
    """
    context = new_context(storage_state=saved_sign_in.storage_state())
    inventory = InventoryPage(context.new_page(), app_url).open()
    expect(inventory.title).to_have_text("Products", timeout=PAGE_READY_TIMEOUT_MS)
    return inventory


@pytest.fixture
def login_as(page: Page, app_url: str) -> Callable[[str], InventoryPage]:
    """Sign in through the UI as any public demo account."""

    def _login(username: str) -> InventoryPage:
        LoginPage(page, app_url).open().login(username, PASSWORD)
        inventory = InventoryPage(page, app_url)
        expect(inventory.title).to_have_text("Products", timeout=PAGE_READY_TIMEOUT_MS)
        return inventory

    return _login


def pytest_html_report_title(report) -> None:
    report.title = "Roy's Playwright E2E QA Report"


def pytest_configure(config: pytest.Config) -> None:
    config.stash[metadata_key]["Target URL"] = os.getenv("BASE_URL", DEFAULT_URL)
    config.stash[metadata_key]["Browser engines"] = (
        "Chromium, Firefox, WebKit (when requested)"
    )
