"""Automated accessibility checks with axe-core.

The suite blocks on ``serious`` and ``critical`` violations only. Moderate and
minor findings on SauceDemo are recorded in ``docs/known-defects.md`` rather
than failing the build, because the target site is not ours to fix.
"""

import pytest
from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

BLOCKING_IMPACTS = {"serious", "critical"}
axe = Axe()

pytestmark = pytest.mark.accessibility


def blocking_violations(page: Page) -> list[str]:
    violations = axe.run(page).response["violations"]
    return [
        f"{v['id']} ({v['impact']}, {len(v['nodes'])} element(s)): {v['help']}"
        for v in violations
        if v["impact"] in BLOCKING_IMPACTS
    ]


def test_login_page(login_page) -> None:
    expect(login_page.submit).to_be_visible()

    assert blocking_violations(login_page.page) == []


def test_inventory_page(inventory_page) -> None:
    assert blocking_violations(inventory_page.page) == []


def test_cart_page(inventory_page, app_url) -> None:
    inventory_page.add("sauce-labs-backpack")
    inventory_page.open_cart()
    expect(CartPage(inventory_page.page, app_url).checkout_button).to_be_visible()

    assert blocking_violations(inventory_page.page) == []


def test_checkout_form(inventory_page, app_url) -> None:
    inventory_page.add("sauce-labs-backpack")
    inventory_page.open_cart()
    CartPage(inventory_page.page, app_url).checkout()
    expect(CheckoutPage(inventory_page.page, app_url).first_name).to_be_visible()

    assert blocking_violations(inventory_page.page) == []
