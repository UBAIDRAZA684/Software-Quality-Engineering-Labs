
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open registration form
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    # Find Submit button
    submit_btn = wait.until(
        lambda d: d.find_element(By.ID, "submit")
    )

    # Scroll to Submit button
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    time.sleep(2)

    # Remove advertisements and footer overlays
    driver.execute_script("""
        document.querySelectorAll(
            '#fixedban, footer, .adplus-anchor'
        ).forEach(element => element.remove());
    """)

    # Submit empty form using JavaScript
    driver.execute_script(
        "arguments[0].click();",
        submit_btn
    )

    time.sleep(2)

    # Locate required fields
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    mobile = driver.find_element(By.ID, "userNumber")

    print("LAB TASK 1: REQUIRED FIELD VALIDATION")
    print("--------------------------------------")

    # Check field border colors
    print("First Name Border:",
          first_name.value_of_css_property("border-color"))

    print("Last Name Border:",
          last_name.value_of_css_property("border-color"))

    print("Mobile Border:",
          mobile.value_of_css_property("border-color"))

    # Check whether form submission was blocked
    modal = driver.find_elements(By.ID, "example-modal-sizes-title-lg")

    if modal:
        print("\nForm was submitted.")
    else:
        print("\nRequired field validation checked.")

finally:
    time.sleep(3)
    driver.quit()
