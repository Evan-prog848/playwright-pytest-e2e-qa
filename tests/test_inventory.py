import pytest
from playwright.sync_api import expect

from tests.data import PRODUCTS

BACKPACK = "sauce-labs-backpack"


@pytest.mark.smoke
def test_inventory_displays_the_expected_catalog(inventory_page) -> None:
    expect(inventory_page.names).to_have_count(len(PRODUCTS))

    assert set(inventory_page.product_names()) == set(PRODUCTS.values())


@pytest.mark.regression
@pytest.mark.parametrize(
    ("option", "descending"),
    [("az", False), ("za", True)],
    ids=["name-a-to-z", "name-z-to-a"],
)
def test_products_can_be_sorted_by_name(
    inventory_page, option: str, descending: bool
) -> None:
    inventory_page.sort_by(option)
    names = inventory_page.product_names()

    assert names == sorted(names, reverse=descending)


@pytest.mark.regression
@pytest.mark.parametrize(
    ("option", "descending"),
    [("lohi", False), ("hilo", True)],
    ids=["price-low-to-high", "price-high-to-low"],
)
def test_products_can_be_sorted_by_price(
    inventory_page, option: str, descending: bool
) -> None:
    inventory_page.sort_by(option)
    prices = inventory_page.product_prices()

    assert prices == sorted(prices, reverse=descending)


@pytest.mark.smoke
def test_adding_a_product_updates_the_cart(inventory_page) -> None:
    inventory_page.add(BACKPACK)

    inventory_page.expect_cart_count(1)
    expect(inventory_page.remove_button(BACKPACK)).to_be_visible()


@pytest.mark.regression
def test_removing_a_product_clears_the_cart_badge(inventory_page) -> None:
    inventory_page.add(BACKPACK)
    inventory_page.expect_cart_count(1)

    inventory_page.remove(BACKPACK)

    inventory_page.expect_cart_count(0)
    expect(inventory_page.add_button(BACKPACK)).to_be_visible()
