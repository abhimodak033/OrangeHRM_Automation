from pages.basePage import BasePage
from locators.login_locators import Login_locators
from config.config import BASE_URL


class LoginPage(BasePage):
    
    def __init__(self, driver):
        super().__init__(driver)
        
    def open_login_page(self):
        self.navigate(BASE_URL)
        
    def login(self,username,password):
        
        self.enter_text(
            Login_locators.USERNAME_TXTBX_XPATH,
            username
        )
        
        print("username entered")
        
        self.enter_text(
            Login_locators.PASSWORD_TXTBX_XPATH,
            password
        )
        
        print("password entered")
        
        self.click(
            Login_locators.LOGIN_BTN_XPATH
        )
     
    def error_message(self):
        return self.get_text(Login_locators.ERROR_MSG_XPATH)  
        
         
    def page_title(self):
        self.get_title()