import re

import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage


@pytest.mark.smoke
def test_multiple_products_persist_in_the_cart(inventory_page, app_url) -> None:
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.add_product("sauce-labs-bike-light")
    inventory_page.open_cart()
    cart = CartPage(inventory_page.page, app_url)

    assert cart.item_names() == [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
    ]


@pytest.mark.regression
def test_a_product_can_be_removed_from_the_cart(inventory_page, app_url) -> None:
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.add_product("sauce-labs-bike-light")
    inventory_page.open_cart()
    cart = CartPage(inventory_page.page, app_url)

    cart.remove_product("sauce-labs-bike-light")

    assert cart.item_names() == ["Sauce Labs Backpack"]


@pytest.mark.regression
def test_continue_shopping_returns_to_inventory(inventory_page, app_url) -> None:
    inventory_page.open_cart()
    cart = CartPage(inventory_page.page, app_url)

    cart.continue_shopping()

    expect(cart.page).to_have_url(re.compile(r".*/inventory\.html$"))
