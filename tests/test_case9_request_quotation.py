import pytest, time
from pages.request_quotation_page import RequestQuotation 
from config.config import Config
from util.browser_factory import get_browser

class Test9:
    def test_case9(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        request = RequestQuotation(driver)

        request.click_request()
        request.fill_quotation("At home","Yes","test","43343","45","456","Public Place","2015","May","2")

        msg = request.get_confirmation_msg()
        assert 'You have saved this quotation!' in msg
        num = request.get_confirmation_num()
        print(num)

        driver.quit()
