import pytest 
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

@pytest.mark.smoke

def test_valid_user_can_login(driver):
    login_page = LoginPage(driver)
    dashboard_page = DashboardPage(driver)

    login_page.login("valid_user","valid_password")
    assert dashboard_page.is_loaded()

