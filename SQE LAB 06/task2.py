from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()

    # Locate website header
    header = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.TAG_NAME, "header"))
    )

    # Capture only header
    header.screenshot("header_screenshot.png")

    print("Header screenshot saved: header_screenshot.png")

finally:
    driver.quit()