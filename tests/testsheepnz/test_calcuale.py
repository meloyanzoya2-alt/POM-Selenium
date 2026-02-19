from math import remainder
from time import sleep

import pytest
from pages.testsheepnz.calculate_page import CalculatePage


# class TestAdd:
#     @pytest.mark.parametrize(
#         'first,second,expected',
#         [
#             pytest.param(5,5,'10', id='add_two_positive_numbers'),
#             pytest.param(0,0,'0',id='add_two_zero_numbers')
#         ]
#     )
#     def test_add(self,driver,first,second,expected):
#         calculate_page = CalculatePage(driver)
#         calculate_page.page_load()
#         calculate_page.type_first(first)
#         calculate_page.type_second(second)
#         calculate_page.calculate_button_click()
#         assert calculate_page.get_answer() == expected

class TestSubtract:
    @pytest.mark.parametrize(
        'first,second,expected',
        [
            # pytest.param(5,2,'3', id='subtract_two_positive_numbers'),
            # pytest.param(10,7, "3",id='subtract_two_numbers'),
            pytest.param(1.5, 1, '0', id='remainder_1'),
            pytest.param(5.1, 2.1, '2', id='remainder_2'),
            pytest.param(50.7, 14, '36', id='remainder_3'),
            pytest.param(11.45, 9, '2', id='remainder_4'),
            pytest.param(7.2, 3, '4', id='remainder_5'),
            pytest.param(15.5, 4.5, '11', id='remainder_6'),
            pytest.param(23.1, 5, '18', id='remainder_7'),
            pytest.param(9.9, 2.5, '7', id='remainder_8'),
            pytest.param(8.8, 3.3, '5', id='remainder_9'),
            pytest.param(12.4, 4, '8', id='remainder_10'),
            pytest.param(20.6, 6, '14', id='remainder_11'),
            pytest.param(18.5, 7, '11', id='remainder_12'),
            pytest.param(30.3, 10, '20', id='remainder_13'),
            pytest.param(14.7, 5, '9', id='remainder_14'),
            pytest.param(6.6, 2, '4', id='remainder_15'),
            pytest.param(19.8, 8, '11', id='remainder_16'),
            pytest.param(25.5, 9, '16', id='remainder_17'),
            pytest.param(13.3, 4, '9', id='remainder_18'),
            pytest.param(17.2, 6, '11', id='remainder_19'),
            pytest.param(22.4, 7, '15', id='remainder_20'),
            pytest.param(1.5,1,'0', id='remainder_21'),
            pytest.param(5.1,2.1,'2',id='remainder_22'),
            pytest.param(50.7,14,'36',id='remainder_23'),
            pytest.param(11.45,9,'2',id='remainder_24'),
            pytest.param(33.7, 6, '27', id='remainder_25')
        ]
    )

    def test_subtract(self,driver,first,second,expected):
        calculate_page = CalculatePage(driver)
        calculate_page.page_load()
        calculate_page.type_first(first)
        calculate_page.type_second(second)
        calculate_page.operation_button()
        calculate_page.integers_button()
        calculate_page.calculate_button_click()
        assert calculate_page.get_answer() == expected