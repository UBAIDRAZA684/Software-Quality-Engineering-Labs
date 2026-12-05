
from selenium import webdriver
from selenium.webdriver.common.by import By

# Start Chrome browser
driver = webdriver.Chrome()

# Open different login website
driver.get("https://the-internet.herokuapp.com/login")

# 1. Locate username using ID
username1 = driver.find_element(By.ID, "username")
print("Username found using ID")

# 2. Locate username using NAME
username2 = driver.find_element(By.NAME, "username")
print("Username found using NAME")

# 3. Locate username using XPATH
username3 = driver.find_element(
    By.XPATH, '//input[@id="username"]'
)
print("Username found using XPATH")

# Close browser
driver.quit()
