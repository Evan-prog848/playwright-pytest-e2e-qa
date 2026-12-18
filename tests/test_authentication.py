import re

import pytest
from playwright.sync_api import expect

from tests.data import LOCKED_OUT_USER, PASSWORD, STANDARD_USER

INVENTORY_URL = re.compile(r".*/inventory\.html$")


@pytest.mark.smoke
def test_standard_user_can_log_in(login_page) -> None:
    login_page.login(STANDARD_USER, PASSWORD)

    expect(login_page.page).to_have_url(INVENTORY_URL)
    expect(login_page.page.get_by_test_id("title")).to_have_text("Products")


@pytest.mark.regression
def test_locked_user_sees_a_clear_error(login_page) -> None:
    login_page.login(LOCKED_OUT_USER, PASSWORD)

    expect(login_page.error).to_contain_text("locked out")


@pytest.mark.regression
def test_invalid_credentials_are_rejected(login_page) -> None:
    login_page.login("not_a_user", "wrong_password")

    expect(login_page.error).to_contain_text("do not match any user")


@pytest.mark.regression
@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("", "", "Username is required"),
        (STANDARD_USER, "", "Password is required"),
    ],
    ids=["empty-username", "empty-password"],
)
def test_required_login_fields_are_validated(
    login_page, username: str, password: str, expected_message: str
) -> None:
    login_page.login(username, password)

    expect(login_page.error).to_contain_text(expected_message)


@pytest.mark.regression
def test_inventory_cannot_be_opened_without_signing_in(login_page, app_url) -> None:
    login_page.page.goto(f"{app_url}/inventory.html")

    expect(login_page.error).to_contain_text(
        "You can only access '/inventory.html' when you are logged in"
    )


@pytest.mark.regression
def test_logout_ends_the_session(inventory_page, app_url) -> None:
    inventory_page.logout()
    expect(inventory_page.page.get_by_test_id("login-button")).to_be_visible()

    inventory_page.page.goto(f"{app_url}/inventory.html")

    expect(inventory_page.page.get_by_test_id("error")).to_contain_text(
        "when you are logged in"
    )
