"""local plugin for"""

from datetime import datetime
from pathlib import Path

import pytest

DESKTOP_RESOLUTIONS = [
    (1920, 1080),
    (1366, 768),
    (1536, 864),
    (1280, 720),
    (1440, 900),
    (2560, 1440),
    (1080, 2400),
]


@pytest.fixture(scope="session")
def url():
    """fixture with url"""
    return "https://www.farpost.ru/zapchasti/"


@pytest.fixture(scope="session")
def screenshots_dir():
    """fixture with screnshot directory"""
    path = Path(__file__).parent / "screenshots"
    path.mkdir(exist_ok=True)
    return path


@pytest.fixture(scope="session")
def timestamp():
    """fixture with timestamp"""
    today = datetime.now().strftime("%Y-%m-%d")
    return today
