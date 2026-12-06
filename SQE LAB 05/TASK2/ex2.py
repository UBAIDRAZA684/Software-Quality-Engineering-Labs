
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Open DemoQA dynamic properties page
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    # Create explicit wait of 15 seconds
    wait = WebDriverWait(driver, 15)

    # Wait until button becomes clickable
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    # Click button
    btn.click()

    print("Button clicked after it became clickable.")

    # Wait until color change element becomes visible
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color change element visible:", elem.text)

finally:
    # Close browser
    driver.quit()
