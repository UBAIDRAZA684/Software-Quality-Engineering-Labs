from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

# Enter first name
first_name = wait.until(
    EC.visibility_of_element_located((By.ID, "firstName"))
)
first_name.send_keys("Ubaid")

# Enter last name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Raza")

# Enter email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("ubaid@example.com")

# Select gender
gender = driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-1']"
)
driver.execute_script("arguments[0].click();", gender)

# Enter mobile number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03001234567")

# Verify entered values
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender Selected:", driver.find_element(
    By.ID, "gender-radio-1"
).is_selected())
print("Mobile:", mobile.get_attribute("value"))

driver.quit()