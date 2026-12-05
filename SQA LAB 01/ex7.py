from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")
alert_button = driver.find_element(By.ID, "alertButton")
alert_button.click()
time.sleep(10)
alert = driver.switch_to.alert
print("alert message", alert.text)
alert.accept()