
from selenium import webdriver
from selenium.webdriver.common.by import By

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Set implicit wait of 10 seconds
    driver.implicitly_wait(10)

    # Open DemoQA dynamic properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate button that appears after 5 seconds
    btn = driver.find_element(By.ID, "enableAfter")

    # Print button text
    print("Button text:", btn.text)

finally:
    # Close browser
    driver.quit()
