import logging
import time
from PytestE2E_project.base_Page import BasePage
from PytestE2E_project.constants import SHOP_BUTTON



class HomePage(BasePage):

    def go_to_shop(self):
        self.capture("before_shop_click")
        self.driver.find_element(*SHOP_BUTTON).click()
        logging.info("click on the shop button")
        self.driver.execute_script("document.body.style.zoom='50%'")
        self.capture("after_shop_click")
        time.sleep(4)

