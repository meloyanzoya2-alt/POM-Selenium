from selenium.webdriver.remote.webdriver import WebDriver
from pages.orange.login import LoginPage
from utils import constants


class TestShop:
    def test_login_success(self, driver: WebDriver):
        login_page = LoginPage(driver)
        login_page.login(constants.LOGIN_USERNAME, constants.LOGIN_PASSWORD)