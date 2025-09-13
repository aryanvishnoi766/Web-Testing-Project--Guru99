import pytest, time
from pages.login_page2 import LoginPage2

@pytest.mark.usefixtures('setup')
class Test5:
    def test_case5(self):
        log_obj = LoginPage2(self.driver)

        log_obj.login('test@gmail.com','testing@123')

        assert 'Enter your Email address and password correct' == log_obj.message()

        current_url = self.driver.current_url
        expected_url = 'https://demo.guru99.com/insurance/v1/index.php'
        assert current_url == expected_url
        time.sleep(2) 