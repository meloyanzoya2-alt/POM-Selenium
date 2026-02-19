from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class GlobalSQ(BasePage):
    bot_url = 'https://www.globalsqa.com/demo-site/spinner/'


    iframe = (By.CSS_SELECTOR, 'div[rel-title= "Simple Spinner"] .demo-frame')
    simple_tab = (By.ID, "Simple Spinner")
    value  = (By.ID, 'spinner')
    get_value_button = (By.ID, 'getvalue')

    def open(self):
        self.driver.get(self.bot_url)

    def simple_click(self):
        self.bot.click(self.simple_tab)

    def switch_to_iframe(self):
        self.switch_to_frame(self.iframe)

    def value_type(self, number):
        self.bot.type(self.value,number)

    def click_get_value_button(self):
        self.bot.click(self.get_value_button)

    def get_alert_value(self) -> str | None:
        return self.get_alert_text()

    def click_ok_alert_popup(self):
        self.alert_handler()


    def bot_spinner(self, number):
        self.open()
        self.simple_click()
        self.switch_to_frame(self.iframe)
        self.value_type(number)
        self.click_get_value_button()
