from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    EMAIL = (By.XPATH,'//*[@id="email"]')
    PASSWORD = (By.XPATH,'//*[@id="password"]')
    CLICK_LOGIN = (By.XPATH,'//*[@id="login-form"]/div[3]/input')

    def login(self,email,password):
        self.enter_text(self.EMAIL,email)
        self.enter_text(self.PASSWORD,password)
        self.click_operation(self.CLICK_LOGIN)