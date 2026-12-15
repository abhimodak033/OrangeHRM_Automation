from selenium.webdriver.support.ui import WebDriverWait  
from selenium.webdriver.support import expected_conditions as EC
  
  
  
class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
        
    def click(self,locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        
    def enter_text(self,locator,text):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()
        element.send_keys(text)
        
    def get_text(self,locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return element.text
    
    def get_title(self):
        return self.driver.title
    
    def navigate(self,url):
        self.driver.get(url)
        
    def get_attribute(self,locator,attribute):
        element = self.wait.until(
            EC.visibility_of_element_located(locator))
        return element.get_attribute(attribute)
