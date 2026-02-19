from pages.login_page import LoginPage

class TestLogin:
    def test_login(self, driver):
        login_page = LoginPage(driver)
        login_page.login("student", "Password123")
