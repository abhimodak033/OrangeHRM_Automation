import pytest
from playwright.sync_api import Playwright
from config.browserFactory import BrowserFactory

@pytest.fixture()
def page(playwright:Playwright):
    
    #with sync_playwright() as playwright:
    browser = BrowserFactory.get_browser(playwright)
    context = browser.new_context()
    page = context.new_page()
            
    yield page
            
    context.close()
    browser.close()