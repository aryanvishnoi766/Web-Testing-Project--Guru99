import pytest, time
from pages.registration_page2 import RegistrationPage2

@pytest.mark.usefixtures('setup')
class Test2:
    def test_case2(self):
        reg_obj = RegistrationPage2(self.driver)
        reg_obj.click_reg_btn()

        reg_obj.user_details('Mr', 2345644, 2006, 'November', 1, 'Full', 2, "Engineer", 'delhi', 'south block', 'India', '722152', 'arya@gmail.com', 'arya@123')

        assert 'First Name, Last_Name is missing' ==  reg_obj.messege()

        print("First Name, Last_Name is missing")

        time.sleep(3)