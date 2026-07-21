import re

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_standard_user_can_log_in(login_page) -> None:
    login_page.login("standard_user", "secret_sauce")

    expect(login_page.page).to_have_url(re.compile(r".*/inventory\.html$"))
    expect(login_page.page.locator('[data-test="title"]')).to_have_text("Products")


@pytest.mark.regression
def test_locked_user_sees_a_clear_error(login_page) -> None:
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.page.locator(login_page.ERROR_MESSAGE)).to_be_visible()
    assert "locked out" in login_page.error_text().lower()


@pytest.mark.regression
def test_invalid_credentials_are_rejected(login_page) -> None:
    login_page.login("not_a_user", "wrong_password")

    assert "do not match any user" in login_page.error_text()


@pytest.mark.regression
@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        ("", "", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
)
def test_required_login_fields_are_validated(
    login_page, username: str, password: str, expected_message: str
) -> None:
    login_page.login(username, password)

    assert expected_message in login_page.error_text()
