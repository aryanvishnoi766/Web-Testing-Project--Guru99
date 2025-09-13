from base.base_page import BasePage
from util.scroll_util import ScrollUtil
from selenium.webdriver.common.by import By

class RequestQuotation(BasePage):
    CLICK_REQUEST = (By.XPATH,'//*[@id="ui-id-2"]')
    BREAKDOWNCOVER = (By.XPATH,'//*[@id="quotation_breakdowncover"]')
    WINDSCREEN_YES = (By.XPATH,'//*[@id="quotation_windscreenrepair_t"]')
    WINDSCREEN_NO = (By.XPATH,'//*[@id="quotation_windscreenrepair_f"]')
    INCIDENTS = (By.XPATH,'//*[@id="quotation_incidents"]')
    REGISTRATION = (By.XPATH,'//*[@id="quotation_vehicle_attributes_registration"]')
    MILEAGE = (By.XPATH,'//*[@id="quotation_vehicle_attributes_mileage"]')
    LOCATION = (By.XPATH,'//*[@id="quotation_vehicle_attributes_parkinglocation"]')
    VALUE = (By.XPATH,'//*[@id="quotation_vehicle_attributes_value"]')
    YEAR = (By.XPATH,'//*[@id="quotation_vehicle_attributes_policystart_1i"]')
    MONTH = (By.XPATH,'//*[@id="quotation_vehicle_attributes_policystart_2i"]')
    DAY = (By.XPATH,'//*[@id="quotation_vehicle_attributes_policystart_3i"]')
    SAVE = (By.XPATH,'//*[@id="new_quotation"]/div[8]/input[3]')
    CONFIRMATION_MSG = (By.XPATH, "/html/body/b[1]")  
    RETRIVAL_NUM = (By.XPATH,"//b[contains(text(),'Your identification number')]/parent::*")

    def click_request(self):
        self.click_operation(self.CLICK_REQUEST)

        
    def fill_quotation(self,breakdowncover,choice,incidents,registration,mileage,value,location,year,month,day):
        self.enter_text(self.BREAKDOWNCOVER,breakdowncover)
        if choice.lower() == 'Yes':
            self.click_operation(self.WINDSCREEN_YES,)
        else:
            self.click_operation(self.WINDSCREEN_NO,)
        self.enter_text(self.INCIDENTS,incidents)
        self.enter_text(self.REGISTRATION,registration)
        self.enter_text(self.MILEAGE,mileage)
        self.enter_text(self.VALUE,value)
        self.enter_text(self.LOCATION,location)
        self.enter_text(self.YEAR,year)
        self.enter_text(self.MONTH,month)
        self.enter_text(self.DAY,day)
        self.click_operation(self.SAVE)
    
    def get_confirmation_msg(self):
        return self.find_web_element(self.CONFIRMATION_MSG).text
    
    def get_confirmation_num(self):
        text = self.find_web_element(self.RETRIVAL_NUM).text
        return text.split(":")[-1].strip()


        

