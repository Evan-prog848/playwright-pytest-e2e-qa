import pytest
from playwright.sync_api import expect


EXPECTED_PRODUCTS = {
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
    "Test.allTheThings() T-Shirt (Red)",
}


@pytest.mark.smoke
def test_inventory_displays_the_expected_catalog(inventory_page) -> None:
    names = inventory_page.product_names()

    assert len(names) == 6
    assert set(names) == EXPECTED_PRODUCTS


@pytest.mark.regression
def test_products_can_be_sorted_by_lowest_price(inventory_page) -> None:
    inventory_page.sort_by("lohi")
    prices = inventory_page.product_prices()

    assert prices == sorted(prices)


@pytest.mark.regression
def test_products_can_be_sorted_by_reverse_name(inventory_page) -> None:
    inventory_page.sort_by("za")
    names = inventory_page.product_names()

    assert names == sorted(names, reverse=True)


@pytest.mark.smoke
def test_adding_a_product_updates_the_cart(inventory_page) -> None:
    inventory_page.add_product("sauce-labs-backpack")

    assert inventory_page.cart_count() == 1
    expect(
        inventory_page.page.locator(
            '[data-test="remove-sauce-labs-backpack"]'
        )
    ).to_be_visible()


@pytest.mark.regression
def test_removing_a_product_clears_the_cart_badge(inventory_page) -> None:
    inventory_page.add_product("sauce-labs-backpack")
    inventory_page.remove_product("sauce-labs-backpack")

    assert inventory_page.cart_count() == 0
