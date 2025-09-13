from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class LoginPage2(BasePage):
    EMAIL = (By.XPATH,'//*[@id="email"]')
    PASSWORD = (By.XPATH,'//*[@id="password"]')
    CLICK_LOGIN = (By.XPATH,'//*[@id="login-form"]/div[3]/input')
    ERROR = (By.XPATH,'//*[@id="login-form"]/div[2]/span/b')

    def login(self,email,password):
        self.enter_text(self.EMAIL,email)
        self.enter_text(self.PASSWORD,password)
        self.click_operation(self.CLICK_LOGIN)

    def message(self):
        return self.find_web_element(self.ERROR).text
    