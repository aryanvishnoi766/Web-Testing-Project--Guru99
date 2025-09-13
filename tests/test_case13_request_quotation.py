import pytest, time
from pages.retrive_quotation_page2 import RetriveQuotation2  
from config.config import Config
from util.browser_factory import get_browser

class Test13:
    def test_case13(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        retrival = RetriveQuotation2(driver)
        
        retrival.click_retrive()
        retrival.fill_retrival('0000')
        assert 'Wrong Retrieve Quotation ID. Please Check...' == retrival.error_message()

        driver.quit()