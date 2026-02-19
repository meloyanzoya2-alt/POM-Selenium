from pages.login_page import LoginPage
from pages.polymer_project import LLoginPage


class TestLogin:
    def test_login2(self, driver):
        login_page = LLoginPage(driver)
        login_page.login(" practice", "SuperSecretPassword!")