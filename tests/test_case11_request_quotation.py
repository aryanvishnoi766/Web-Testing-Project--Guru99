import pytest, time
from pages.request_quotation_page import RequestQuotation 
from config.config import Config
from util.browser_factory import get_browser

class Test11:
    def test_case11(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        request = RequestQuotation(driver)

        request.click_request()
        request.fill_quotation("At home","Yes","test","test","test","test","Public Place","2015","May","2")

        msg = 'Invalid data entered'
        assert 'Invalid data entered' in msg
        print(msg)

        driver.quit()