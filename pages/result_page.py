from locators.result_page_locators import ResultPageLocators as L
from pages.base_page import BasePage


class ResultPage(BasePage):
    def wait_until_loaded(self):
        self.wait_for_url(self.cfg["result_path"])
        self.find(L.OUTPUT_VALUE)

    def get_output_label(self) -> str:
        return self.get_text(L.OUTPUT_LABEL)

    def get_output_value(self) -> int:
        return int(self.get_text(L.OUTPUT_VALUE))

    def click_back_to_home(self):
        self.click(L.BACK_TO_HOME_BUTTON)
