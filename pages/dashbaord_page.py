from base.base_page import BasePage
from selenium.webdriver.common.by import By

class Dashboard(BasePage):
    MENU = (By.XPATH, '//*[@id="menu"]')

    def show_menu_items(self):
        elements_with_id = self.finf_multiple_web_elements(
            (By.XPATH, f"{self.MENU[1]}//*[@id]")
        )

        all_ids = [
            el.get_attribute("id") 
            for el in elements_with_id 
            if el.get_attribute("id") and not el.get_attribute("id").startswith("ui-id")
        ]

        return all_ids