import os
import pytest
from pages.loginPage import LoginPage
from pages.dashboardPage import DashboardPage
from playwright.sync_api import expect

VALID_PASSWORD = os.getenv("ORANGEHRM_PASSWORD")

class TestLogin:
    @pytest.mark.parametrize(
    "username,password,expected_result",[
        pytest.param(
            "Admin",
            VALID_PASSWORD,
            "dashboard",
            id="TC_LOGIN_01_valid_login"
        ),
        pytest.param(
            "Admin",
            "wrongpassword",
            "Invalid credentials",
            id= "TC_LOGIN_02_invalid_password"
        ),
        pytest.param(
            "wrongusername",
            VALID_PASSWORD,
            "Invalid credentials",
            id="TC_LOGIN_03_invalid_username"
        ),
        pytest.param(
            "wrongusername",
            "wrongpassword",
            "Invalid credentials",
            id= "TC_LOGIN_04_invalid_username_password"
        )      
    ]
    )
    def test_login(self,page,username,password,expected_result):
        
        loginpage = LoginPage(page)
        dashboardpage = DashboardPage(page)
        loginpage.open_login_page()
        loginpage.login(username,password)
        print("Current URL:", page.url)
        if expected_result == "dashboard":
            assert dashboardpage.is_dashboard_visible()
        else:
            actual_result = loginpage.error_msg()
            assert actual_result == expected_result