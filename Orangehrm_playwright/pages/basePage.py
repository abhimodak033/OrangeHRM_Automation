

class BasePage:
    
    def __init__(self,page):
        self.page = page
        
    def navigate(self,url):
        self.page.goto(url)
        
    def click(self,locator):
        self.page.locator(locator).click()
        
    def enter_text(self,locator,text):
        self.page.locator(locator).fill(text)
        
    def get_text(self,locator):
        return self.page.locator(locator).inner_text()
    
    def get_attribute(self,locator,attribute):
        return self.page.locator(locator).get_attribute(attribute)
    
    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()
    
    def get_title(self):
        return self.page.title()