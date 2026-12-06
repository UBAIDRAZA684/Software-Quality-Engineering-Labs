
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Click confirm button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Print confirmation message
    print("Confirm text:", confirm.text)

    # Click Cancel
    confirm.dismiss()

    # Read result from webpage
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )

    print("Page result:", result.text)

finally:
    driver.quit()