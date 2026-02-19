from time import sleep

from pages.practic_page import Practice

    # def test_add_row(self, driver):
    #     page = Practice(driver)
    #     page.open()
    #     page.click_add()
    #     assert page.get_message_text() == "Row 2 was added"
    #     assert page.row_2_exists(), 'Row 2 was found'

class TestPractice:

    def test_add_and_edit_row(self, driver):
        page = Practice(driver)

        page.open_url()


        page.click_add()
        assert page.get_confirmation_text() == "Row 2 was added"
        assert page.is_row_2_present()

        initial_text = "Pizza2"
        page.input_text(initial_text)
        page.save_click()
        assert page.get_confirmation_text() == "Row 2 was saved"
        assert page.get_row_2_input_value() == initial_text


        page.clear_row_2_input()
        new_text = "Burger"
        page.input_text(new_text)
        page.save_click()

        assert page.get_confirmation_text() == "Row 2 was saved"
        assert page.get_row_2_input_value() == new_text
