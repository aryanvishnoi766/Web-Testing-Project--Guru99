from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class RetriveQuotation3(BasePage):
    RETRIVE = (By.XPATH,'//*[@id="ui-id-3"]')
    SUBMIT = (By.XPATH,'//*[@id="getquote"]')
    MESSAGE = (By.XPATH,'//*[@id="tabs-1"]/h2')

    def click_retrive(self):
        self.click_operation(self.RETRIVE)
    
    def fill_retrival(self):
        self.click_operation(self.SUBMIT)
    
    def error_message(self):
        return self.find_web_element(self.MESSAGE).text