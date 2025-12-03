import logging
import time

from PytestE2E_project.base_Page import BasePage
from PytestE2E_project.constants import CART_ITEM_NAME, CHECKOUT_GREEN_BUTTON


class CheckoutPage(BasePage):

    def get_cart_item(self):
        logging.info("grabing the text")
        return self.driver.find_element(*CART_ITEM_NAME).text

    def proceed_to_purchase(self):
        self.driver.find_element(*CHECKOUT_GREEN_BUTTON).click()
        logging.info("click on the checkout")
        self.capture("Checkout")
        time.sleep(4)
