import re

import allure
import pytest
from playwright.sync_api import expect

from data.login_data import LOGIN_DATA
from pages.login_page import LoginPage


@allure.epic("Automation Exercise")
@allure.feature("Login")
class TestLogin:
    @allure.story("Login valid")
    @allure.title("Login dengan kredensial valid")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_valid_credentials(self, page):
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(
            LOGIN_DATA["valid_user"]["email"],
            LOGIN_DATA["valid_user"]["password"],
        )
        login_page.expect_logged_in_as(LOGIN_DATA["valid_user"]["name"])
        expect(page).not_to_have_url(re.compile(r"/login$"))

    @allure.story("Login negatif")
    @allure.title("Login dengan password salah")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_invalid_password(self, page):
        data = LOGIN_DATA["invalid_password"]
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(data["email"], data["password"])
        expect(login_page.error_message()).to_be_visible()
        expect(login_page.error_message()).to_contain_text(data["error_message"])
        expect(page).to_have_url(re.compile(r"/login$"))

    @allure.story("Login negatif")
    @allure.title("Login dengan email yang belum terdaftar")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_unregistered_email(self, page):
        data = LOGIN_DATA["unregistered_email"]
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(data["email"], data["password"])
        expect(login_page.error_message()).to_be_visible()
        expect(login_page.error_message()).to_contain_text(data["error_message"])
        expect(page).to_have_url(re.compile(r"/login$"))

    @allure.story("Login negatif")
    @allure.title("Login dengan format email tidak valid")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_invalid_email_format(self, page):
        data = LOGIN_DATA["invalid_email_format"]
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(data["email"], data["password"])
        expect(page).to_have_url(re.compile(r"/login$"))
        expect(login_page.heading()).to_be_visible()

    @allure.story("Login negatif")
    @allure.title("Login dengan field kosong")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_empty_fields(self, page):
        data = LOGIN_DATA["empty"]
        login_page = LoginPage(page)
        login_page.open()
        login_page.login(data["email"], data["password"])
        expect(page).to_have_url(re.compile(r"/login$"))
        expect(login_page.heading()).to_be_visible()
