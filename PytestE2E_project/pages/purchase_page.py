import logging
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from PytestE2E_project.base_Page import BasePage
from PytestE2E_project.constants import COUNTRY_INPUT, COUNTRY_SUGGESTION, TERMS_CHECKBOX, PURCHASE_BUTTON, \
    SUCCESS_ALERT


class PurchasePage(BasePage):

    def enter_country(self, country):
        self.driver.find_element(*COUNTRY_INPUT).send_keys(country)
        logging.info("Enter the country name")
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located(COUNTRY_SUGGESTION)).click()
        logging.info("click on the country")
        self.capture("Country")

    def agree_terms(self):
        self.driver.find_element(*TERMS_CHECKBOX).click()
        logging.info("click on the checkbox")
        self.capture("Checkbox")
        time.sleep(4)

    def purchase(self):
        self.driver.find_element(*PURCHASE_BUTTON).click()
        logging.info("click on the purchase")
        self.capture("Purchase Button")
        time.sleep(4)

    def get_success_message(self):
        message = self.driver.find_element(*SUCCESS_ALERT).text.strip()

        logging.info(f"Success message displayed: {message}")
        self.capture("Final Message")
        time.sleep(2)

        return message