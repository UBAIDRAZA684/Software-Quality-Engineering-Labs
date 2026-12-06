
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.maximize_window()

    websites = [
        ("https://www.wikipedia.org", "wikipedia.png"),
        ("https://www.google.com", "google.png"),
        ("https://www.python.org", "python.png")
    ]

    for url, filename in websites:

        driver.get(url)

        # Wait for page body to load
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        # Save screenshot
        driver.save_screenshot(filename)

        print("Screenshot saved:", filename)

finally:
    driver.quit()
