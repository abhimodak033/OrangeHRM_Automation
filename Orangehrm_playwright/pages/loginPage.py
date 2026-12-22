from pages.basePage import BasePage
from config.config import BASE_URL
from locators.login_locators import LoginLocators

class LoginPage(BasePage):
    
    def __init__(self, page):
        super().__init__(page)
        
    def open_login_page(self):
        self.navigate(BASE_URL)
        
    def enter_username(self,username):
        self.enter_text(LoginLocators.USERNAME_CSS_LOCATOR,username)
        
    def enter_password(self,password):
        self.enter_text(LoginLocators.PASSWORD_CSS_LOCATOR,password)
        
    def click_login_btn(self):
        self.click(LoginLocators.LOGIN_BTN_CSS_LOCATOR)
        
    def login(self,username,password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_btn()
        
    def error_msg(self):
        return self.get_text(LoginLocators.ERROR_MSG_XPATH)