import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.regression
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)
   
    login_page.login("invalid_user","wrong_password")
    assert login_page.is_error_visible()
    assert not dashboard_page.is_loaded()