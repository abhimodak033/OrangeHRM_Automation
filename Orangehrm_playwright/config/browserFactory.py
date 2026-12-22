 

class BrowserFactory:
    @staticmethod
    def get_browser(playwright,browser_name = "chrome",headless = None):
        
        if browser_name.lower() == "chrome":
            browser = playwright.chromium.launch(headless=headless)
        elif browser_name.lower() == "firefox":
            browser = playwright.firefox.launch(headless=headless)
        elif browser_name.lower() == "edge" :
            browser = playwright.chromium.launch(
                channel = "msedge",
                headless = headless)  
        else :
            raise ValueError(f"{browser_name} browser is not valid")
            
        return browser