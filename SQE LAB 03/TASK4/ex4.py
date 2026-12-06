from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.maximize_window()

# Locate the first checkbox
checkbox = wait.until(
    EC.presence_of_element_located(
        (By.XPATH, "(//input[@type='checkbox'])[1]")
    )
)

# Record initial state
initial_state = checkbox.is_selected()
print("Initial State:", initial_state)

# Click checkbox
checkbox.click()

new_state = checkbox.is_selected()
print("State After First Click:", new_state)

# Click checkbox again
checkbox.click()

final_state = checkbox.is_selected()
print("State After Second Click:", final_state)

# Verify it returned to original state
print("Returned to Original State:", final_state == initial_state)

driver.quit()