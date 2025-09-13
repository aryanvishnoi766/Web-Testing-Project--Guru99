from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class Logout(BasePage):
    LOGOUT_BTN = (By.XPATH,'/html/body/div[3]/form/input')

    def click_logout(self):
        self.click_operation(self.LOGOUT_BTN)