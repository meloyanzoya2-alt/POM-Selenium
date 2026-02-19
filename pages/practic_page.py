from os.path import exists

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
#
#
# class Practice(BasePage):
#     url = 'https://practicetestautomation.com/practice-test-exceptions/'
#     add_button = (By.ID, 'add_btn')
#     save_button = (By.ID,'save_btn')
#     confirmation_text = (By.ID, 'confirmation')
#     row_2 = (By.ID,'row2')
#
#
#     def open(self):
#         self.driver.get(self.url)
#
#     def click_add(self):
#         self.bot.click(self.add_button)
#
#     def get_confirmation_text(self):
#         return self.bot.get_text(self.confirmation_text)
#
#     def get_message_text(self) -> None:
#         self.wait_for_element_visible(self.confirmation_text)
#         return self.bot.element_text(self.confirmation_text)
#
#     def row_2_exists(self) -> bool:
#         return self.is_element_present(self.row_2, step_name='Check Row 2 exists')
#
#
#
#
# Բացել էջը
# Սեղմել Add կոճակը
# Սպասել, մինչև երկրորդ տողը բեռնվի
# Մուտքագրել տեքստ երկրորդ input դաշտում
# Սեղմել Save կոճակը՝ օգտագործելով By.name("Save") locator-ը
# Ստուգել, որ տեքստը պահպանվել է



from selenium.webdriver.common.by import By


from selenium.webdriver.common.by import By

from selenium.webdriver.common.by import By

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class Practice(BasePage):

    url = "https://practicetestautomation.com/practice-test-exceptions/"

    add_button = (By.ID, "add_btn")
    confirmation_message = (By.ID, "confirmation")
    row_2_input = (By.XPATH, "//div[@id='row2']//input")
    save_button = (By.XPATH, "//div[@id='row2']//button[@id='save_btn']")
    edit_button = (By.ID, "edit_btn")

    def open_url(self):
        self.load(self.url)

    def click_add(self):
        element = self.wait_for_element_visible(self.add_button)
        element.click()

    def get_confirmation_text(self) -> str:
        element = self.wait_for_element_visible(self.confirmation_message)
        return element.text

    def is_row_2_present(self) -> bool:
        return self.is_element_present(self.row_2_input, step_name="Check Row 2 exists")

    def input_text(self, text: str):
        element = self.wait_for_element_visible(self.row_2_input)
        element.send_keys(text)

    def save_click(self):
        element = self.wait_for_element_visible(self.save_button)
        element.click()

    def get_row_2_input_value(self) -> str:
        element = self.wait_for_element_visible(self.row_2_input)
        return element.get_attribute("value")

    def click_edit(self):

        WebDriverWait(self.driver, 10).until(
            lambda d: self.get_confirmation_text() == "Row 2 was saved"
        )
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.edit_button)
        )
        element.click()

    def clear_row_2_input(self):
        element = self.wait_for_element_visible(self.row_2_input)
        element.clear()

