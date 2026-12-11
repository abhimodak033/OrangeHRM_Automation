from selenium import webdriver


class DriverFactory:
    @staticmethod
    def getDriver(browser = "chrome"):
        if browser.lower() == "chrome":
            options = webdriver.ChromeOptions()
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
            