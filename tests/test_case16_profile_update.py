import pytest, time
from pages.profile_page2 import Profile2
from config.config import Config
from util.browser_factory import get_browser


class Test16:
    def test_case16(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()
        profile = Profile2(driver)
        profile.click_profile()

        profile.user_details('Mr', 2345644, 2006, 'November', 1, 2, "Engineer", 'delhi', 'south block', 'India', '722152')
        profile.submit()
        print("All fields are required")
        driver.quit()