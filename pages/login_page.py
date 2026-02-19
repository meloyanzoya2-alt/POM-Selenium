from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    login_page_url = "https://practicetestautomation.com/practice-test-login/"
    username_locator = (By.ID, "username")
    password_locator = (By.ID, "password")
    login_button_locator = (By.ID, "submit")
    success_message_locator = (By.CLASS_NAME, "post-title")
    success_message = "Logged In Successfully"

    def page_load(self):
        self.load(self.login_page_url)

    def type_username(self, username):
        self.bot.type(self.username_locator, username)

    def type_password(self, password):
        self.bot.type(self.password_locator, password)

    def click_login_button(self):
        self.bot.click(self.login_button_locator)

    def is_login_successful(self):
        return self.success_message == self.bot.element_text(self.success_message_locator)

    def login(self, username, password):
        self.page_load()
        self.type_username(username)
        self.type_password(password)
        self.click_login_button()
        assert self.is_login_successful(), f"Login Failed"
