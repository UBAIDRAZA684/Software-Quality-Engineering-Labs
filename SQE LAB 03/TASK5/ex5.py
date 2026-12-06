from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()

# Locate radio button labels
male_label = wait.until(
    EC.presence_of_element_located(
        (By.CSS_SELECTOR, "label[for='gender-radio-1']")
    )
)

female_label = driver.find_element(
    By.CSS_SELECTOR, "label[for='gender-radio-2']"
)

# Select Male
driver.execute_script("arguments[0].click();", male_label)

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")

print("After selecting Male:")
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())

# Select Female
driver.execute_script("arguments[0].click();", female_label)

print("\nAfter selecting Female:")
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())

driver.quit()