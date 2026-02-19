from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class LLoginPage(BasePage):
    login_page_url = 'https://practice.expandtesting.com/login'
    username_locator = (By.ID, 'username')
    password_locator = (By.ID,'password')
    login_locator = (By.ID, 'submit-login')
    logout_locator = (By.CLASS_NAME, 'button secondary')


    def page_load(self):
        self.load(self.login_page_url)

    def type_username(self, username):
        self.bot.type(self.username_locator, username)

    def type_password(self, password):
        self.bot.type(self.password_locator, password)

    def click_login_button(self):
        self.bot.click(self.login_locator)

    def logout_button(self):
        self.bot.type(self.logout_locator)


    def login(self, username, password):
        self.page_load()
        self.bot.scroll_by_amount(0, 800)
        self.type_username(username)
        self.type_password(password)
        self.click_login_button()
