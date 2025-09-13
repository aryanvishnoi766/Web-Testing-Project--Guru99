import pytest, time
from pages.retrive_quotation_page import RetriveQuotation  
from config.config import Config
from util.browser_factory import get_browser

class Test12:
    def test_case12(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        retrival = RetriveQuotation(driver)
        
        retrival.click_retrive()
        retrival.fill_retrival('49364')
        assert 'Insurance Name' == retrival.check_heading()

        driver.quit()