import allure
import pytest

from fixtures.browser import *  # noqa: F401,F403
from fixtures.login import *  # noqa: F401,F403


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page") or item.funcargs.get("login")
    if page is None or page.is_closed():
        return
    try:
        allure.attach(
            page.screenshot(),
            name="screenshot-kegagalan",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        pass
