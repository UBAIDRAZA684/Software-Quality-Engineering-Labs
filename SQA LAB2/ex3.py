
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# Open Wikipedia
driver.get("https://www.wikipedia.org/")

# Find all links
links = driver.find_elements(By.TAG_NAME, "a")

# Print total links
print("Total links found:", len(links))

# Close browser
driver.quit()
