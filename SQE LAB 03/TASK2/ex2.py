
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Step 1: Launch browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

# Step 2: Open webpage
driver.get("https://the-internet.herokuapp.com/checkboxes")
driver.maximize_window()

# Step 3: Locate checkbox using ID
checkbox = wait.until(
    EC.presence_of_element_located((By.XPATH, "(//input[@type='checkbox'])[1]"))
)

# Step 4: Check initial state
print("Initial Checkbox State:", checkbox.is_selected())

# Step 5: Click checkbox
checkbox.click()

# Step 6: Verify checkbox state
print("After Clicking Checkbox:", checkbox.is_selected())

# Open radio button practice page
driver.get("https://demoqa.com/automation-practice-form")

# Step 7: Locate Male radio button label
male_label = wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, "label[for='gender-radio-1']")
    )
)

# Step 8: Click radio button label
driver.execute_script("arguments[0].click();", male_label)

# Step 9: Verify radio button state
male_radio = driver.find_element(By.ID, "gender-radio-1")

print("Male Radio Button Selected:", male_radio.is_selected())

# Step 10: Close browser
driver.quit()
print("Browser Closed Successfully")
