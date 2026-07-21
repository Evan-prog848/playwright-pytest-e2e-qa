from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = '[data-test="username"]'
    PASSWORD = '[data-test="password"]'
    LOGIN_BUTTON = '[data-test="login-button"]'
    ERROR_MESSAGE = '[data-test="error"]'

    def open(self) -> "LoginPage":
        self.open_path("/")
        return self

    def login(self, username: str, password: str) -> None:
        self.page.locator(self.USERNAME).fill(username)
        self.page.locator(self.PASSWORD).fill(password)
        self.page.locator(self.LOGIN_BUTTON).click()

    def error_text(self) -> str:
        return self.page.locator(self.ERROR_MESSAGE).inner_text()
