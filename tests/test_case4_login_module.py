import pytest, time
from pages.login_page import LoginPage

@pytest.mark.usefixtures('setup')
class Test4:
    def test_case4(self):
        log_obj = LoginPage(self.driver)

        log_obj.login('arya@gmail.com','arya@123')

        current_url = self.driver.current_url
        expected_url = 'https://demo.guru99.com/insurance/v1/header.php'

        assert current_url == expected_url
        time.sleep(2)