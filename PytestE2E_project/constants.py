from selenium.webdriver.common.by import By

# Home Page
SHOP_BUTTON = (By.XPATH, "//*[text()='Shop']")

# Shop Page
PRODUCT_BUTTON_DYNAMIC = "//h4[normalize-space()='{}']/parent::div/following-sibling::div//button"
CHECKOUT_BUTTON = (By.XPATH, "//a[contains(@class,'nav-link btn')]")

# Checkout Page
CART_ITEM_NAME = (By.XPATH, "//h4[@class='media-heading']/a")
CHECKOUT_GREEN_BUTTON = (By.XPATH, "//*[@class='btn btn-success']")

# Purchase Page
COUNTRY_INPUT = (By.ID, "country")
COUNTRY_SUGGESTION = (By.XPATH, "//div[@class='suggestions']/ul/li/a")
TERMS_CHECKBOX = (By.XPATH, "//*[contains(@class,'checkbox-primary')]")
PURCHASE_BUTTON = (By.XPATH, "//*[@class='btn btn-success btn-lg']")
SUCCESS_ALERT = (By.XPATH, "//*[contains(@class,'alert-success')]")
# sample constants
