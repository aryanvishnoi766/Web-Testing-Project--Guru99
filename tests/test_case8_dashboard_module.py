import pytest, time
from pages.dashboard_page2 import Dashboard2
from config.config import Config
from util.browser_factory import get_browser

class Test8:
    def test_case8(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()

        dash_obj = Dashboard2(driver)
        menu_ids = dash_obj.show_menu_items()
        for item in menu_ids:
            dash_obj.click_menu_item(item)

        time.sleep(2)
        driver.quit()