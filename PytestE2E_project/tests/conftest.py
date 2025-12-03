import pytest
from pytest_html import extras
from selenium import webdriver

import logging

@pytest.fixture()
def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def attach(request):
    if not hasattr(request.node, "extras"):
        request.node.extras = []
    return request.node.extras


# Hook for screenshot attachment (pytest >= 8.x, 9.x)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # ALWAYS ensure report.extras exists
    if not hasattr(report, "extras"):
        report.extras = []

    # Extra items collected from POM
    extra_items = getattr(item, "extras", [])

    processed = []
    for entry in extra_items:
        entry_type, path = entry
        if entry_type == "image":
            processed.append(extras.image(path))
        else:
            processed.append(path)

    report.extras.extend(processed)

    # Auto screenshot on failure
    if report.failed and "driver" in item.funcargs:
        driver = item.funcargs["driver"]
        file_name = f"screenshots/{item.name}_failed.png"
        driver.save_screenshot(file_name)
        report.extras.append(extras.image(file_name))

