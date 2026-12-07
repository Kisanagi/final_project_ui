import allure

from locators.logout_locator import LogoutLocator


class LogoutPage:
    def __init__(self, page):
        self.page = page

    @allure.step("Klik tombol Logout")
    def logout(self):
        self.page.locator(LogoutLocator.LOGOUT_LINK).click()

    def login_heading(self):
        return self.page.get_by_role("heading", name=LogoutLocator.LOGIN_HEADING)

    def logged_in_name(self):
        return self.page.locator(LogoutLocator.LOGGED_IN_NAME)

    def logout_link(self):
        return self.page.locator(LogoutLocator.LOGOUT_LINK)
