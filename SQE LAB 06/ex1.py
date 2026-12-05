from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()

    # Wait for page heading to appear
    WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.ID, "www-wikipedia-org"))
    )

    # Save browser screenshot
    driver.save_screenshot("wikipedia_screenshot.png")

    print("Screenshot saved: wikipedia_screenshot.png")

    # Get screenshot as Base64
    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 characters:", len(screenshot_b64))

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG bytes:", len(screenshot_bytes))

finally:
    driver.quit()