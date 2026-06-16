# pylint: disable = R0913, R0917

"""module for checking UI of zapchasti-section"""

import pytest

from conftest import DESKTOP_RESOLUTIONS


@pytest.mark.parametrize("width, height", DESKTOP_RESOLUTIONS)
def test_different_resolutions(browser, width, height, screenshots_dir, timestamp, url):
    """проверка разещения основных подкатегорий в категории автозапчасти"""
    context = browser.new_context(
        viewport={
            "width": width,
            "height": height,
        }
    )

    page = context.new_page()

    page.goto(url, wait_until="networkidle")

    # возможна капча
    page.locator('[data-role="bulletin-link"]').first.wait_for(
        state="visible", timeout=120 * 1000
    )

    # последняя опция первой колонки автозапчастей
    last_zapchast = page.locator("#query .itemsTableCol2 .col1 .item").last
    last_zapchast.wait_for(state="visible", timeout=5 * 1000)
    last_zapchast.scroll_into_view_if_needed()

    page.screenshot(
        path=screenshots_dir / f"{timestamp}_{width}x{height}.png", full_page=False
    )

    context.close()
