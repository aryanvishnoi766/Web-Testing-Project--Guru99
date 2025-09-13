import pytest, time
from pages.login_page3 import LoginPage3

@pytest.mark.usefixtures('setup')
class Test4:
    def test_case4(self):
        log_obj = LoginPage3(self.driver)

        log_obj.login()
        assert 'Enter your Email address and password' == log_obj.messege()
        time.sleep(2)