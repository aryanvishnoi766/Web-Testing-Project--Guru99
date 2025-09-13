import pytest, time
from pages.retrive_quotation_page3 import RetriveQuotation3  
from config.config import Config
from util.browser_factory import get_browser

class Test13:
    def test_case14(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        retrival = RetriveQuotation3(driver)
        
        retrival.click_retrive()
        retrival.fill_retrival()
        print("Quotation ID is required")
        assert 'Broker Insurance WebPage' == retrival.error_message()

        driver.quit()