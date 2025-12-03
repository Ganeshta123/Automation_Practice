import logging
import time

from selenium.webdriver.common.by import By

from PytestE2E_project.base_Page import BasePage
from PytestE2E_project.constants import PRODUCT_BUTTON_DYNAMIC, CHECKOUT_BUTTON
from PytestE2E_project.utilites.ScreenShot import take_screenshot
from PytestE2E_project.utilites.report_helper import attach_to_report


class ShopPage(BasePage):


    def add_product_to_cart(self, item_name):
        self.capture("Item")
        xpath = PRODUCT_BUTTON_DYNAMIC.format(item_name)
        self.driver.find_element(By.XPATH, xpath).click()
        logging.info("Iteams clcicked")
        self.capture("After Item")


    def go_to_checkout(self):
        self.driver.find_element(*CHECKOUT_BUTTON).click()
        logging.info("clicked on the item checkout")
        self.capture("Checkout button")
        time.sleep(4)
