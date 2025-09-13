import pytest, time
from pages.profile_page import  Profile
from config.config import Config
from util.browser_factory import get_browser


class Test15:
    def test_case15(self):
        driver = get_browser('chrome')
        driver.get(Config.DASHBOARD_URL)
        driver.maximize_window()
        profile = Profile(driver)
        profile.click_profile()

        profile.user_details('Mr', 'aryan', 'vishnoi', 2345644, 2006, 'November', 1, 2, "Engineer", 'delhi', 'south block', 'India', '722152')
        profile.submit()
        driver.quit()