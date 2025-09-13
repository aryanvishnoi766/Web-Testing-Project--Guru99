import pytest, time
from pages.dashbaord_page import Dashboard
from config.config import Config
from util.browser_factory import get_browser

class Test7:
    def test_case7(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        dash_obj = Dashboard(driver)
        expected_results = ['home', 'newquote', 'retrieve', 'profile', 'editprofile']
        print(dash_obj.show_menu_items())
        assert dash_obj.show_menu_items() == expected_results

        time.sleep(2)
        driver.quit()