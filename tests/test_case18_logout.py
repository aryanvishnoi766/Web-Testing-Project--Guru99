import pytest, time
from pages.logout_page2 import Logout2
from config.config import Config
from util.browser_factory import get_browser

class Test18:
    def test_case18(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()
        logout = Logout2(driver)
        
        logout.click_logout()
        logout.press_back()
        driver.quit()