
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Click the simple alert button
    driver.find_element(By.ID, "alertButton").click()

    # Wait for alert
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to alert
    alert = driver.switch_to.alert

    # Read alert message
    print("Alert text:", alert.text)

    # Accept alert by clicking OK
    alert.accept()

    print("Alert accepted successfully.")

finally:
    driver.quit()
