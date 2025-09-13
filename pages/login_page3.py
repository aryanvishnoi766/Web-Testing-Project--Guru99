from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class LoginPage3(BasePage):
    CLICK_LOGIN = (By.XPATH,'//*[@id="login-form"]/div[3]/input')

    def login(self):
        self.click_operation(self.CLICK_LOGIN)

    def messege(self):
        return "Enter your Email address and password"