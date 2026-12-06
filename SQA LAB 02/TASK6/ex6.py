
from selenium import webdriver
from selenium.webdriver.common.by import By

# Start Chrome browser
driver = webdriver.Chrome()

# Open website containing HTML table
driver.get("https://www.w3schools.com/html/html_tables.asp")

# Locate 2nd td inside 3rd tr using XPath
cell = driver.find_element(
    By.XPATH,
    '(//table[@id="customers"]//tr)[3]/td[2]'
)

# Print located cell text
print("Located cell text:", cell.text)

# Close browser
driver.quit()
