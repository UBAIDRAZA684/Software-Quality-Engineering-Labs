from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://the-internet.herokuapp.com/dropdown")
driver.maximize_window()

# Locate dropdown
dropdown_element = wait.until(
    EC.presence_of_element_located((By.ID, "dropdown"))
)

dropdown = Select(dropdown_element)

# Select by visible text
dropdown.select_by_visible_text("Option 1")
print("Selected by Visible Text:", dropdown.first_selected_option.text)

# Select by index
dropdown.select_by_index(2)
print("Selected by Index:", dropdown.first_selected_option.text)

# Select by value
dropdown.select_by_value("1")
print("Selected by Value:", dropdown.first_selected_option.text)

driver.quit()