import allure
from playwright.sync_api import expect

from locators.login_locator import LoginLocator
from utils.config import URL_PROD


class LoginPage:
    def __init__(self, page):
        self.page = page

    @allure.step("Buka halaman login")
    def open(self):
        self.page.goto(f"{URL_PROD}/login")

    @allure.step("Isi email {email} dan password")
    def fill_credentials(self, email, password):
        self.page.locator(LoginLocator.EMAIL_INPUT).fill(email)
        self.page.locator(LoginLocator.PASSWORD_INPUT).fill(password)

    @allure.step("Klik tombol Login")
    def click_login(self):
        self.page.locator(LoginLocator.LOGIN_BUTTON).click()

    @allure.step("Login dengan email {email}")
    def login(self, email, password):
        self.fill_credentials(email, password)
        self.click_login()

    def heading(self):
        return self.page.get_by_role("heading", name=LoginLocator.LOGIN_HEADING)

    def error_message(self):
        return self.page.locator(LoginLocator.ERROR_MESSAGE)

    def logged_in_name(self):
        return self.page.locator(LoginLocator.LOGGED_IN_NAME)

    @allure.step("Verifikasi berhasil login sebagai {name}")
    def expect_logged_in_as(self, name):
        expect(self.logged_in_name()).to_have_text(name)
