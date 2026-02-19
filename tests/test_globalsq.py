from time import sleep

from pages.globalsq import GlobalSQ

class TestGlobalSQ:

    def test_global(self, driver):
        page = GlobalSQ(driver)
        result = page.bot_spinner('100')
        assert result == '100', f"Expected 100 but got {result}"

