import os
from selenium import webdriver


class DriverFactory:
    @staticmethod
    def getDriver(browser = "chrome"):
        if browser.lower() == "chrome":
            options = webdriver.ChromeOptions()
            
            if os.getenv("CI","").lower() == True:
                options.add_argument("--headless = new")
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--disable-gpu")
                options.add_argument("--windows-size=1920,1080")
            else:
                options.add_argument("--start-maximized")
            driver = webdriver.Chrome(options=options)
            
        elif browser.lower() == "edge":
            driver = webdriver.Edge()
            
        elif browser.lower() == "firefox":
            driver = webdriver.Firefox()
            
        else:
            raise ValueError(f"Unsupported browser: {browser}")
            
        driver.implicitly_wait(10)
        
        return driver
            