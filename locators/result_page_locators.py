"""Web elements of /qa/result (assumed - site is hypothetical)."""
from selenium.webdriver.common.by import By


class ResultPageLocators:
    LOGO = (By.ID, "logo")
    TITLE = (By.ID, "app-title")
    LOGIN_LINK = (By.LINK_TEXT, "Login")
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    OUTPUT_LABEL = (By.ID, "output-label")
    OUTPUT_VALUE = (By.ID, "output-value")
    BACK_TO_HOME_BUTTON = (By.XPATH, "//button[normalize-space()='Back to Home']")
