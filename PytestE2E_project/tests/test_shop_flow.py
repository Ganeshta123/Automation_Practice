import json
import pytest

from Automation_Practice.PytestE2E_project.config import BASE_URL
from Automation_Practice.PytestE2E_project.pages.checkout_page import CheckoutPage
from Automation_Practice.PytestE2E_project.pages.home_page import HomePage
from Automation_Practice.PytestE2E_project.pages.purchase_page import PurchasePage
from Automation_Practice.PytestE2E_project.pages.shop_page import ShopPage
#GanesH I am pushing changes
path="C:/Users/P467773/PycharmProjects/E2E/pythonProject5/PytestE2E_project/Data/test_data.json"
data = json.load(open(path))

@pytest.mark.parametrize("item", data["shop_flow"])
def test_shop_flow(driver,attach,item):
    country = item["country"]
    product = item["product"]
    driver.get(BASE_URL)
    home = HomePage(driver,attach)
    home.go_to_shop()

    shop = ShopPage(driver,attach)
    shop.add_product_to_cart(product)
    shop.go_to_checkout()

    checkout = CheckoutPage(driver,attach)
    assert checkout.get_cart_item() == product
    checkout.proceed_to_purchase()

    purchase = PurchasePage(driver,attach)
    purchase.enter_country(country)
    purchase.agree_terms()
    purchase.purchase()

    msg = purchase.get_success_message()
    assert "Success!" in msg
