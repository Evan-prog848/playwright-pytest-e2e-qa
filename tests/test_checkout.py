import os
import re
from pathlib import Path

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def begin_checkout(inventory_page, app_url) -> CheckoutPage:
    inventory_page.add_product("sauce-labs-backpack")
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

    assert expected_message in checkout.error_text()


@pytest.mark.regression
def test_checkout_total_equals_item_total_plus_tax(inventory_page, app_url) -> None:
    checkout = begin_checkout(inventory_page, app_url)
    checkout.submit_customer_info("Test", "User", "10001")

    assert checkout.total() == pytest.approx(
        checkout.item_total() + checkout.tax(), abs=0.01
    )


@pytest.mark.smoke
def test_customer_can_complete_checkout(inventory_page, app_url) -> None:
    checkout = begin_checkout(inventory_page, app_url)
    checkout.submit_customer_info("Test", "User", "10001")
    checkout.finish()

    expect(checkout.page).to_have_url(re.compile(r".*/checkout-complete\.html$"))
    expect(checkout.page.locator(checkout.COMPLETE_HEADER)).to_have_text(
        "Thank you for your order!"
    )
    expect(checkout.page.locator(checkout.COMPLETE_TEXT)).to_contain_text(
        "Your order has been dispatched"
    )

    if os.getenv("PORTFOLIO_CAPTURE") == "1":
        screenshot_path = (
            Path(__file__).resolve().parents[1]
            / "docs"
            / "images"
            / "checkout-success.png"
        )
        checkout.page.screenshot(path=str(screenshot_path), full_page=True)
