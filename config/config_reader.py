import configparser
import os
from pathlib import Path

_FILE = Path(__file__).parent / "config.ini"


def load_config() -> dict:
    cp = configparser.ConfigParser()
    cp.read(_FILE)
    return {
        "base_url": os.getenv("BASE_URL", cp["env"]["base_url"]),
        "input_path": cp["env"]["input_path"],
        "result_path": cp["env"]["result_path"],
        "browser": os.getenv("BROWSER", cp["browser"]["name"]),
        "headless": os.getenv("HEADLESS", cp["browser"]["headless"]).lower() == "true",
        "explicit_wait": cp["browser"].getint("explicit_wait"),
        "page_load_timeout": cp["browser"].getint("page_load_timeout"),
        "screenshot_on_failure": cp["browser"].getboolean("screenshot_on_failure"),
    }
