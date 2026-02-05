import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.regression

def test_user_can_logout(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver) 
   
    login_page.login("valid_user", "valid_password")
    assert dashboard_page.is_loaded()

    dashboard_page.logout()
    assert not dashboard_page.is_loaded()