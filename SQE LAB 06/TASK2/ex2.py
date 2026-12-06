from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    # Open Google
    driver.get("https://www.google.com")
    driver.maximize_window()

    # Locate Google logo
    logo = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "img[alt='Google']")
        )
    )

    # Save only the logo screenshot
    logo.screenshot("google_logo.png")

    print("Element screenshot saved: google_logo.png")

finally:
    driver.quit()