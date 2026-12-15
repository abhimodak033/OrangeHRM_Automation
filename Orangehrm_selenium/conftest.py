import pytest
from config.driverFactory import DriverFactory

@pytest.fixture()
def driver():
    
    driver =  DriverFactory.getDriver()
    
    yield driver
     
    driver.quit()