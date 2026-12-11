"""Behave hooks: browser setup/teardown and screenshot on failure."""
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from config.config_reader import load_config      # noqa: E402
from utils.driver_factory import create_driver     # noqa: E402


def before_all(context):
    context.config_data = load_config()


def before_scenario(context, scenario):
    context.driver = create_driver(context.config_data)


def after_step(context, step):
    if step.status == "failed" and context.config_data["screenshot_on_failure"]:
        shots = ROOT / "screenshots"
        shots.mkdir(exist_ok=True)
        name = f"{context.scenario.name[:40]}_{datetime.now():%H%M%S}".replace(" ", "_")
        context.driver.save_screenshot(str(shots / f"{name}.png"))


def after_scenario(context, scenario):
    if getattr(context, "driver", None):
        context.driver.quit()
