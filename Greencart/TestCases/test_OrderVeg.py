import logging

from Greencart.Pages.HomePage import HomePage


def test_orderveg1(driver):
    logging.info("Opening Home Page")
    Home= HomePage(driver)
    Home.search("ber")
    Home.submit()
    Home.veglist()
    Home.cart_proceed()
    Home.checkout()