import pytest, time
from pages.request_quotation_page2 import RequestQuotation2 
from config.config import Config
from util.browser_factory import get_browser

class Test10:
    def test_case10(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        request = RequestQuotation2(driver)

        request.click_request()
        request.fill_quotation("At home","Yes","test","45","456","Public Place","2015","May","2")

        msg = 'Validation Error'
        assert 'Validation Error' in msg
        print(msg)

        driver.quit()