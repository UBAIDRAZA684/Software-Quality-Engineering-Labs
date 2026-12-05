from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.python.org")
# Store title before refresh
title_before = driver.title
print("Before Refresh:", title_before)
# Refresh page
driver.refresh()
# Store title after refresh
title_after = driver.title
print("After Refresh:", title_after)
# Compare titles
if title_before == title_after:
    print("Title remained the same.")
else:
    print("Title changed.")
driver.quit()
