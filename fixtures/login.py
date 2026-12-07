import pytest

from data.login_data import LOGIN_DATA
from pages.login_page import LoginPage


@pytest.fixture
def login(page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        LOGIN_DATA["valid_user"]["email"],
        LOGIN_DATA["valid_user"]["password"],
    )
    login_page.expect_logged_in_as(LOGIN_DATA["valid_user"]["name"])
    return page
