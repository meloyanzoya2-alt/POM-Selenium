from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from tests.conftest import driver


class CalculatePage(BasePage):
    login_page_url = "https://testsheepnz.github.io/BasicCalculator.html"
    first_number = (By.ID, "number1Field")
    second_number = (By.ID, "number2Field")
    operation = (By.ID, 'selectOperationDropdown')
    calculate_button = (By.ID, "calculateButton")
    answer = (By.ID, 'numberAnswerField')
    integers_click = (By.ID, 'integerSelect')

    def page_load(self):
        self.load(self.login_page_url)

    def type_first(self, number):
        self.bot.type(self.first_number, number)

    def type_second(self, number):
        self.bot.type(self.second_number, number)

    def integers_button(self):
        self.bot.click(self.integers_click)


    def calculate_button_click(self):
        self.bot.click(self.calculate_button)

    def operation_button(self):
        self.bot.select_by_visible_text(
            self.operation,
            "Subtract")

    def get_answer(self):
        return self.find_element(self.answer).get_attribute('value')


