import pytest
from config.driverFactory import DriverFactory

@pytest.fixture()
def page():
    
    browser =  DriverFactory.getDriver()
    
    yield browser
     
    browser.quit()