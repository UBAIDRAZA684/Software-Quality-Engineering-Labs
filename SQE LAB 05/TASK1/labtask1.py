
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    # 1. Wait for Enable After button
    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    button.click()
    print("Enable After button clicked successfully.")

    # 2. Wait for Color Change element
    color_element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color Change element found:", color_element.text)

    # 3. Wait for Visible After button
    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Visible After button found:", visible_button.text)

    visible_button.click()
    print("Visible After button clicked successfully.")

finally:
    driver.quit()
