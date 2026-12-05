from selenium import webdriver
driver = webdriver.Chrome()
# Open first website
driver.get("https://www.google.com")
print("Website 1:", driver.title)
print("URL:", driver.current_url)
# Open second website
driver.get("https://www.wikipedia.org")
print("Website 2:", driver.title)
print("URL:", driver.current_url)
# Open third website
driver.get("https://www.python.org")
print("Website 3:", driver.title)
print("URL:", driver.current_url)
# Go back twice
driver.back()
driver.back()
print("After Back Twice:", driver.title)
# Go forward once
driver.forward()
print("After Forward:", driver.title)
driver.quit()
