import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from tests.data import PRODUCTS

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"


def open_cart_with(inventory_page, app_url, *product_slugs: str) -> CartPage:
    for slug in product_slugs:
        inventory_page.add(slug)
    inventory_page.expect_cart_count(len(product_slugs))
    inventory_page.open_cart()
    return CartPage(inventory_page.page, app_url)


@pytest.mark.smoke
def test_multiple_products_persist_in_the_cart(inventory_page, app_url) -> None:
    cart = open_cart_with(inventory_page, app_url, BACKPACK, BIKE_LIGHT)

    expect(cart.item_names).to_have_text([PRODUCTS[BACKPACK], PRODUCTS[BIKE_LIGHT]])


@pytest.mark.regression
def test_a_product_can_be_removed_from_the_cart(inventory_page, app_url) -> None:
    cart = open_cart_with(inventory_page, app_url, BACKPACK, BIKE_LIGHT)

    cart.remove(BIKE_LIGHT)

    expect(cart.item_names).to_have_text([PRODUCTS[BACKPACK]])


@pytest.mark.regression
def test_cart_contents_survive_a_page_reload(inventory_page, app_url) -> None:
    cart = open_cart_with(inventory_page, app_url, BACKPACK)

    cart.page.reload()

    expect(cart.item_names).to_have_text([PRODUCTS[BACKPACK]])


@pytest.mark.regression
def test_continue_shopping_returns_to_inventory(inventory_page, app_url) -> None:
    inventory_page.open_cart()
    cart = CartPage(inventory_page.page, app_url)

    cart.continue_shopping()

    expect(cart.page).to_have_url(re.compile(r".*/inventory\.html$"))
