import pytest, time
from pages.registration_page import RegistrationPage

@pytest.mark.usefixtures('setup')
class Test1:
    def test_case1(self):
        reg_obj = RegistrationPage(self.driver)
        reg_obj.click_reg_btn()

        reg_obj.user_details('Mr', 'aryan', 'vishnoi', 2345644, 2006, 'November', 1, 'Full', 2, "Engineer", 'delhi', 'south block', 'India', '722152', 'arya@gmail.com', 'arya@123')

        current_url = self.driver.current_url
        expected_url = 'https://demo.guru99.com/insurance/v1/index.php'

        assert current_url == expected_url
        print("Confirmation message or redirection to login page is displayed.")

        time.sleep(3)