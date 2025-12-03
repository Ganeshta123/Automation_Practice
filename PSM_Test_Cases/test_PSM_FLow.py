import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10)
driver.get("https://papm-qa.kp.org/PasswordVault/v10/logon")
driver.find_element(By.XPATH,"//*[@data-testid='PAPM Admin']").click()
time.sleep(4)
driver.find_element(By.CSS_SELECTOR,"#user_pass_form_username_field").send_keys("P467773v")
driver.find_element(By.CSS_SELECTOR,"#user_pass_form_password_field").send_keys("20162000@Gani")
time.sleep(4)
driver.find_element(By.CSS_SELECTOR,".p-button-label").click()
time.sleep(4)
