"""Regression checks for defects that SauceDemo seeds into its test accounts.

Each check asserts the *correct* behaviour and runs twice:

* as ``standard_user``, a control run that must pass. It proves the check
  itself works, so an expected failure below is the defect and not a broken
  locator;
* as the defective account, marked ``xfail(strict=True)`` with the defect ID
  from ``docs/known-defects.md``. If the defect is ever fixed, the check
  unexpectedly passes, ``strict`` turns that into a failure, and the team
  knows to close the defect and remove the mark.
"""

import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from tests.data import CUSTOMER, ERROR_USER, PROBLEM_USER, PRODUCTS, STANDARD_USER

pytestmark = pytest.mark.known_defect

CONTROL = pytest.param(STANDARD_USER, id="control-standard_user")


def defective(username: str, defect_id: str, summary: str):
    return pytest.param(
        username,
        id=username,
        marks=pytest.mark.xfail(
            strict=True,
            reason=f"{defect_id}: {summary} (see docs/known-defects.md)",
        ),
    )


def go_to_checkout(inventory, app_url) -> CheckoutPage:
    inventory.add("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(inventory.page, app_url).checkout()
    return CheckoutPage(inventory.page, app_url)


@pytest.mark.parametrize(
    "username",
    [
        CONTROL,
        defective(PROBLEM_USER, "BUG-DEMO-001", "every product shows the same image"),
    ],
)
def test_each_product_has_its_own_image(login_as, username: str) -> None:
    inventory = login_as(username)
    expect(inventory.images).to_have_count(len(PRODUCTS))

    assert len(set(inventory.image_sources())) == len(PRODUCTS)


@pytest.mark.parametrize(
    "username",
    [
        CONTROL,
        defective(PROBLEM_USER, "BUG-DEMO-002", "sorting by price has no effect"),
    ],
)
def test_sorting_by_price_reorders_products(login_as, username: str) -> None:
    inventory = login_as(username)
    inventory.sort_by("lohi")
    prices = inventory.product_prices()

    assert prices == sorted(prices)


@pytest.mark.parametrize(
    "username",
    [
        CONTROL,
        defective(PROBLEM_USER, "BUG-DEMO-003", "some Add to cart buttons do nothing"),
    ],
)
def test_every_product_can_be_added_to_the_cart(login_as, username: str) -> None:
    inventory = login_as(username)
    for slug in PRODUCTS:
        inventory.add_button(slug).click()

    expect(inventory.cart_badge).to_have_text(str(len(PRODUCTS)), timeout=2_000)


@pytest.mark.parametrize(
    "username",
    [
        CONTROL,
        defective(
            PROBLEM_USER, "BUG-DEMO-004", "typing a last name edits the first name"
        ),
    ],
)
def test_checkout_name_fields_keep_what_was_typed(
    login_as, app_url, username: str
) -> None:
    checkout = go_to_checkout(login_as(username), app_url)

    checkout.first_name.fill(CUSTOMER["first_name"])
    checkout.last_name.fill(CUSTOMER["last_name"])

    assert checkout.first_name.input_value() == CUSTOMER["first_name"]
    assert checkout.last_name.input_value() == CUSTOMER["last_name"]


@pytest.mark.parametrize(
    "username",
    [
        CONTROL,
        defective(ERROR_USER, "BUG-DEMO-005", "Finish does not complete the order"),
    ],
)
def test_finish_completes_the_order(login_as, app_url, username: str) -> None:
    checkout = go_to_checkout(login_as(username), app_url)
    checkout.submit_customer_info(**CUSTOMER)
    expect(checkout.finish_button).to_be_visible()

    checkout.finish()

    expect(checkout.page).to_have_url(
        re.compile(r".*/checkout-complete\.html$"), timeout=3_000
    )
