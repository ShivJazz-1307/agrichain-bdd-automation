"""Common Selenium actions with explicit waits, shared by all pages."""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, cfg: dict):
        self.driver = driver
        self.cfg = cfg
        self.wait = WebDriverWait(driver, cfg["explicit_wait"])

    def open(self, path: str):
        self.driver.get(f"{self.cfg['base_url']}{path}")

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text: str):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find(locator).text.strip()

    def get_value(self, locator) -> str:
        return self.find(locator).get_attribute("value")

    def wait_for_url(self, path: str):
        self.wait.until(EC.url_to_be(f"{self.cfg['base_url']}{path}"))
