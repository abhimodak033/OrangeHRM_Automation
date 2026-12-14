import os
import pytest
from pages.loginPage import LoginPage

VALID_PWD = os.getenv("ORANGEHRM_PASSWORD")

@pytest.mark.parametrize(
    "username,password,expected_result",[
        pytest.param(
            "Admin",
            VALID_PWD,
            "dashboard",
            id="TC_LOGIN_01_valid_login"
        ),
        pytest.param(
            "Admin",
            "wrongpassword",
            "Invalid credentials",
            id="TC_LOGIN_02_invalid_password"
        ),
        pytest.param(
            "Wronguser",
            VALID_PWD,
            "Invalid credentials",
            id="TC_LOGIN_03_invalid_username"
        ),
        pytest.param(
            "Wronguser",
            "Wrongpassword",
            "Invalid credentials",
            id="TC_LOGIN_04_invalid_username_password"
            
        )
    ]
)
def test_login(driver,username,password,expected_result):
    
    login_page = LoginPage(driver)
    
    login_page.open_login_page()
    login_page.login(username,password)
    
    if expected_result == "dashboard":
        assert "dashboard" in driver.current_url.lower()
    else:
        actual_result = login_page.error_message() 
        assert actual_result == expected_result
    