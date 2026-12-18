import os
import re
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from tests.data import CUSTOMER

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def begin_checkout(inventory_page, app_url, *product_slugs: str) -> CheckoutPage:
    for slug in product_slugs or (BACKPACK,):
        inventory_page.add(slug)
    inventory_page.open_cart()
    CartPage(inventory_page.page, app_url).checkout()
    return CheckoutPage(inventory_page.page, app_url)


@pytest.mark.regression
@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected_message"),
    [
        ("", "", "", "First Name is required"),
        ("Test", "", "", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_checkout_required_fields_are_validated(
    inventory_page,
    app_url,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_message: str,
) -> None:
    checkout = begin_checkout(inventory_page, app_url)

    checkout.submit_customer_info(first_name, last_name, postal_code)

    expect(checkout.error).to_contain_text(expected_message)


@pytest.mark.regression
def test_order_summary_adds_up(inventory_page, app_url) -> None:
    checkout = begin_checkout(inventory_page, app_url, BACKPACK, BIKE_LIGHT)
    checkout.submit_customer_info(**CUSTOMER)
    expect(checkout.item_prices).to_have_count(2)

    item_total = checkout.amount(checkout.subtotal)
    assert item_total == pytest.approx(sum(checkout.listed_item_prices()), abs=0.01)
    assert checkout.amount(checkout.total) == pytest.approx(
        item_total + checkout.amount(checkout.tax), abs=0.01
    )


@pytest.mark.smoke
def test_customer_can_complete_checkout(inventory_page, app_url) -> None:
    checkout = begin_checkout(inventory_page, app_url)
    checkout.submit_customer_info(**CUSTOMER)
    checkout.finish()

    expect(checkout.page).to_have_url(re.compile(r".*/checkout-complete\.html$"))
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    expect(checkout.complete_text).to_contain_text("Your order has been dispatched")

    if os.getenv("PORTFOLIO_CAPTURE") == "1":
        screenshot_path = (
            Path(__file__).resolve().parents[1]
            / "docs"
            / "images"
            / "checkout-success.png"
        )
        checkout.page.screenshot(path=str(screenshot_path), full_page=True)
