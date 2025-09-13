import pytest, time
from pages.logout_page import Logout
from config.config import Config
from util.browser_factory import get_browser

class Test17:
    def test_case17(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()
        logout = Logout(driver)
        
        logout.click_logout()
        time.sleep(2)
        current_url = driver.current_url
        expected_url = 'https://demo.guru99.com/insurance/v1/index.php'
        assert current_url in expected_url

        driver.quit()