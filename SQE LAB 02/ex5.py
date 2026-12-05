
from selenium import webdriver
from selenium.webdriver.common.by import By

# Start Chrome browser
driver = webdriver.Chrome()

# Open form website
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Find all text input elements using CSS Selector
inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]'
)

# Print total matching elements
print("Total text inputs found:", len(inputs))

# Print identifying attributes
for item in inputs:
    print("ID:", item.get_attribute("id"))
    print("Name:", item.get_attribute("name"))

# Close browser
driver.quit()
