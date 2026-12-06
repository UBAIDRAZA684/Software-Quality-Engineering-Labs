
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Click prompt button
    driver.find_element(By.ID, "promtButton").click()

    # Wait for prompt dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to prompt
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt message:", prompt.text)

    # Enter name
    prompt.send_keys("Ubaid Raza")

    # Accept prompt
    prompt.accept()

    # Verify response on webpage
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Prompt response:", result.text)

finally:
    driver.quit()
