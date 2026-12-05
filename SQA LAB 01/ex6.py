from selenium import webdriver

driver = webdriver.Chrome()

# Maximize browser
driver.maximize_window()
# First website
driver.get("https://www.google.com")
print("First Title:", driver.title)
print("First URL:", driver.current_url)
# Second website
driver.get("https://www.wikipedia.org")
print("Second Title:", driver.title)
print("Second URL:", driver.current_url)
# Back
driver.back()
print("After Back:", driver.title)
# Forward
driver.forward()
print("After Forward:", driver.title)
# Refresh
driver.refresh()
print("After Refresh:", driver.title)
# Close browser
driver.quit()
