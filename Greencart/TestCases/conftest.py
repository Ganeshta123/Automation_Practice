import pytest

from selenium import webdriver

from Greencart.config import BaseURl


@pytest.fixture
def driver():
    driver=webdriver.Chrome()
    driver.get(BaseURl)
    driver.maximize_window()
    yield driver
    driver.close()