"""Web elements of /qa/input (assumed - site is hypothetical)."""
from selenium.webdriver.common.by import By


class InputPageLocators:
    LOGO = (By.ID, "logo")
    TITLE = (By.ID, "app-title")
    LOGIN_LINK = (By.LINK_TEXT, "Login")
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    STRING_INPUT = (By.ID, "string-input")
    SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Submit']")
    VALIDATION_MSG = (By.ID, "input-error")
