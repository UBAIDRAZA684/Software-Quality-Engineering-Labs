
from selenium import webdriver

# Start Chrome
driver = webdriver.Chrome()

# Maximize Chrome window
driver.maximize_window()

# Open Python website
driver.get("https://www.python.org")

# Print current URL
print("Current URL:", driver.current_url)

# Print page title
print("Page Title:", driver.title)

# Close browser
driver.quit()
