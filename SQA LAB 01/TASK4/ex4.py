from selenium import webdriver
driver = webdriver.Chrome()
driver.get("https://www.google.com")
print("First Page:", driver.title)
driver.get("https://www.wikipedia.org")
print("Second Page:", driver.title)
driver.get("https://www.python.org")
print("Third Page:", driver.title)
# Back twice
driver.back()
print("After First Back:", driver.title)
driver.back()
print("After Second Back:", driver.title)
# Forward once
driver.forward()
print("After Forward:", driver.title)
driver.quit()
