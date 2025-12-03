import logging
import time

from Greencart.BaseClass import BasePage
from Greencart.constants import *


class HomePage(BasePage):



    def search(self,Text):
        self.driver.find_element(*Search).send_keys(Text)
        logging.info("Searched the text",Text)
        time.sleep(4)

    def submit(self):
        self.driver.find_element(*Submit)
        logging.info("clicked on the submit button")
        time.sleep(4)

    def veglist(self):
        vegetable=self.driver.find_elements(*vegetables)
        print(len(vegetable))
        assert len(vegetables) > 0
        for result in vegetable:
            result.find_element(*Add_button).click()
            time.sleep(2)

    def cart_proceed(self):
        self.driver.find_element(*cart).click()

    def checkout(self):
        self.driver.find_element(*proceed_Checkout).click()




