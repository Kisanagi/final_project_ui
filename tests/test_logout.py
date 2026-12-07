import re

import allure
from playwright.sync_api import expect

from pages.logout_page import LogoutPage


@allure.epic("Automation Exercise")
@allure.feature("Logout")
class TestLogout:
    @allure.story("Logout valid")
    @allure.title("Logout dari akun yang sedang login")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_logout(self, login):
        logout_page = LogoutPage(login)
        logout_page.logout()
        expect(login).to_have_url(re.compile(r"/login$"))
        expect(logout_page.login_heading()).to_be_visible()
        expect(logout_page.logged_in_name()).to_have_count(0)

    @allure.story("Logout negatif")
    @allure.title("Sesi login tidak tersedia setelah logout")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cannot_access_account_after_logout(self, login):
        logout_page = LogoutPage(login)
        logout_page.logout()
        expect(logout_page.logout_link()).to_have_count(0)
        login.goto("https://www.automationexercise.com/products")
        expect(logout_page.logged_in_name()).to_have_count(0)
        expect(logout_page.login_heading()).not_to_be_visible()
