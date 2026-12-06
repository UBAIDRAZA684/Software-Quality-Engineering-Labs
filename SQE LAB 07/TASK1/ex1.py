
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    # Find Submit button
    submit_btn = wait.until(
        lambda d: d.find_element(By.ID, "submit")
    )

    # Scroll to button
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    time.sleep(2)

    # Remove fixed overlays if they cover the button
    driver.execute_script("""
        document.querySelectorAll(
            '#fixedban, footer, .adplus-anchor'
        ).forEach(element => element.remove());
    """)

    # Click using JavaScript
    driver.execute_script(
        "arguments[0].click();",
        submit_btn
    )

    time.sleep(2)

    # Check required fields
    fields = {
        "First Name": driver.find_element(By.ID, "firstName"),
        "Last Name": driver.find_element(By.ID, "lastName"),
        "Mobile": driver.find_element(By.ID, "userNumber")
    }

    print("Required Field Validation Results")
    print("----------------------------------")

    for name, element in fields.items():
        print(name, "Border Color:",
              element.value_of_css_property("border-color"))

    print("\nValidation test completed.")

finally:
    time.sleep(3)
    driver.quit()
