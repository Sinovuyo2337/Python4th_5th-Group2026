import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
time.sleep(2)

driver.maximize_window()
#driver.get("https://ndosisimplifiedautomation.vercel.app/#overview")
#time.sleep(2)
#driver.find_element(By.XPATH, "//span[normalize-space()='Login']").click()
#time.sleep(2)
#driver.find_element(By.ID, "login-email").send_keys("TestSino@gmail.com")
#time.sleep(2)
#driver.find_element(By.ID, "login-password").send_keys("@12345667")
#.find_element(By.ID, "login-submit").click()
#time.sleep(5)