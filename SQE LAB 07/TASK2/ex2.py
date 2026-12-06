from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    # Fill other required fields so email validation can be tested
    wait.until(
        EC.visibility_of_element_located((By.ID, "firstName"))
    ).send_keys("Ubaid")

    driver.find_element(By.ID, "lastName").send_keys("Raza")

    driver.find_element(
        By.CSS_SELECTOR, "label[for='gender-radio-1']"
    ).click()

    driver.find_element(By.ID, "userNumber").send_keys("0300123456")

    # Locate email field and submit button
    email_field = driver.find_element(By.ID, "userEmail")
    submit_btn = driver.find_element(By.ID, "submit")

    invalid_emails = [
        "notanemail",
        "missing@",
        "@nodomain.com",
        "user@.com"
    ]

    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)

        # Trigger browser validation
        driver.execute_script(
            "arguments[0].click();", submit_btn
        )

        message = email_field.get_attribute("validationMessage")
        print(f"Email: {email} -> Validation: {message}")

    # Enter valid-format email
    email_field.clear()
    email_field.send_keys("test@example.com")

    print(
        "Valid-format email:",
        email_field.get_attribute("value")
    )

    print("Email format validation completed.")

finally:
    driver.quit()