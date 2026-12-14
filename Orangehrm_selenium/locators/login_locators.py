from selenium.webdriver.common.by import By


class Login_locators:
    
    USERNAME_TXTBX_XPATH = (By.XPATH,"//input[@name='username']")
    
    PASSWORD_TXTBX_XPATH = (By.XPATH,"//input[@name='password']")
    
    LOGIN_BTN_XPATH = (By.XPATH,"//button[@type='submit']")
    
    ERROR_MSG_XPATH = (By.XPATH,"//p[text()='Invalid credentials']")
    
    