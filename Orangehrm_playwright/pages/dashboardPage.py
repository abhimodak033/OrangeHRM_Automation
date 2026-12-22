from pages.basePage import BasePage
from locators.dashboard_locators import Dashboard_locators
from playwright.sync_api import expect

class DashboardPage(BasePage):
    
    def __init__(self, page):
        super().__init__(page)
        
    def is_dashboard_visible(self):
        expect(self.page.locator(
           Dashboard_locators.DASHBOARD_HEADER
        )).to_be_visible()

        return True