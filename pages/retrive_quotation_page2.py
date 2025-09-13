from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class RetriveQuotation2(BasePage):
    RETRIVE = (By.XPATH,'//*[@id="ui-id-3"]')
    ENTER_NUM = (By.XPATH,'//*[@id="tabs-3"]/form/input[1]')
    SUBMIT = (By.XPATH,'//*[@id="getquote"]')
    HEADING = (By.XPATH,'/html/body/table/tbody/tr[1]/td[1]/b')
    MESSAGE = (By.XPATH,'/html/body/b')

    def click_retrive(self):
        self.click_operation(self.RETRIVE)
    
    def fill_retrival(self,num):
        self.enter_text(self.ENTER_NUM,num)
        self.click_operation(self.SUBMIT)
    
    def check_heading(self):
        return self.find_web_element(self.HEADING).text
    
    def error_message(self):
        return self.find_web_element(self.MESSAGE).text