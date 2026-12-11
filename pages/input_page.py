from locators.input_page_locators import InputPageLocators as L
from pages.base_page import BasePage


class InputPage(BasePage):
    def load(self):
        self.open(self.cfg["input_path"])
        self.find(L.STRING_INPUT)

    def wait_until_loaded(self):
        self.wait_for_url(self.cfg["input_path"])
        self.find(L.STRING_INPUT)

    def enter_string(self, text: str):
        self.type_text(L.STRING_INPUT, text)

    def click_submit(self):
        self.click(L.SUBMIT_BUTTON)

    def get_input_value(self) -> str:
        return self.get_value(L.STRING_INPUT)
