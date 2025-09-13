import pytest, time
from pages.registration_page3 import RegistrationPage3

@pytest.mark.usefixtures('setup')
class Test3:
    def test_case3(self):
        reg_obj = RegistrationPage3(self.driver)
        reg_obj.click_reg_btn()

        reg_obj.user_details('Mr', 'aryan', 'vishnoi', 2345644, 2006, 'November', 1, 'Full', 2, "Engineer", 'delhi', 'south block', 'India', '722152', '5345@353', 'arya@123')

        assert 'Enter a valid email address' ==  reg_obj.messege()
        print("Enter a valid email address")


        time.sleep(3)