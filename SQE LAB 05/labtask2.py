
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    # Open webpage
    driver.get("https://demoqa.com/dynamic-properties")

    # Test implicit wait
    driver.implicitly_wait(10)

    start_time = time.time()

    button1 = driver.find_element(By.ID, "enableAfter")

    implicit_time = time.time() - start_time

    print("Implicit Wait Button:", button1.text)
    print("Implicit Wait Time:", round(implicit_time, 2), "seconds")

    # Refresh page to restart the delay
    driver.refresh()

    # Test explicit wait
    wait = WebDriverWait(driver, 10)

    start_time = time.time()

    button2 = wait.until(
        EC.presence_of_element_located((By.ID, "enableAfter"))
    )

    explicit_time = time.time() - start_time

    print("Explicit Wait Button:", button2.text)
    print("Explicit Wait Time:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()
