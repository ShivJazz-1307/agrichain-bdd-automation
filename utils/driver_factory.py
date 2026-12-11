"""Browser initialisation. Selenium 4 Selenium Manager downloads drivers automatically."""
from selenium import webdriver


def create_driver(cfg: dict):
    browser = cfg["browser"].lower()
    headless = cfg["headless"]

    if browser == "chrome":
        opts = webdriver.ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--window-size=1366,768")
        driver = webdriver.Chrome(options=opts)
    elif browser == "firefox":
        opts = webdriver.FirefoxOptions()
        if headless:
            opts.add_argument("-headless")
        driver = webdriver.Firefox(options=opts)
    elif browser == "edge":
        opts = webdriver.EdgeOptions()
        if headless:
            opts.add_argument("--headless=new")
        driver = webdriver.Edge(options=opts)
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.set_page_load_timeout(cfg["page_load_timeout"])
    return driver
