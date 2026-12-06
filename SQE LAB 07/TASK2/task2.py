
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open registration form
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    # Locate phone number field
    mobile = wait.until(
        EC.presence_of_element_located((By.ID, "userNumber"))
    )

    # Enter alphabetic characters
    mobile.clear()
    mobile.send_keys("abcxyz")

    time.sleep(1)

    # Read the actual value
    entered_value = mobile.get_attribute("value")

    print("LAB TASK 2: PHONE NUMBER VALIDATION")
    print("-----------------------------------")
    print("Entered Characters: abcxyz")
    print("Actual Field Value:", entered_value)

    # Check whether letters were accepted
    if entered_value == "":
        print("Test Passed: Alphabetic characters were rejected.")
    elif entered_value.isdigit():
        print("Test Passed: Only numeric characters were accepted.")
    else:
        print("Test Result: Alphabetic characters were accepted.")

finally:
    time.sleep(3)
    driver.quit()
