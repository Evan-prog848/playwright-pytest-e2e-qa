import os
import re

import pytest
from playwright.sync_api import Page, expect
from pytest_metadata.plugin import metadata_key

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def app_url() -> str:
    return os.getenv("BASE_URL", "https://www.saucedemo.com")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    return {
        **browser_context_args,
        "viewport": {"width": 1440, "height": 900},
        "locale": "en-US",
    }


@pytest.fixture
def login_page(page: Page, app_url: str) -> LoginPage:
    return LoginPage(page, app_url).open()


@pytest.fixture
def inventory_page(page: Page, app_url: str) -> InventoryPage:
    login = LoginPage(page, app_url).open()
    login.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile(r".*/inventory\.html$"))
    return InventoryPage(page, app_url)


def pytest_html_report_title(report) -> None:
    report.title = "Roy's Playwright E2E QA Report"


def pytest_configure(config: pytest.Config) -> None:
    config.stash[metadata_key]["Target URL"] = os.getenv(
        "BASE_URL", "https://www.saucedemo.com"
    )
    config.stash[metadata_key]["Browser engines"] = (
        "Chromium, Firefox, WebKit (when requested)"
    )
