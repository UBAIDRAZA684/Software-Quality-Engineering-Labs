
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
import tempfile
import time

# Sample registration form
html_code = """
<!DOCTYPE html>
<html>
<head>
    <title>Password Validation</title>
</head>
<body>

    <h2>Registration Form</h2>

    <form id="registrationForm">

        <label>Password:</label>
        <input type="password" id="password">
        <br><br>

        <label>Confirm Password:</label>
        <input type="password" id="confirmPassword">
        <br><br>

        <button type="submit" id="submit">Register</button>

    </form>

    <h3 id="message"></h3>

    <script>
        document.getElementById("registrationForm")
        .addEventListener("submit", function(event) {

            event.preventDefault();

            let password =
                document.getElementById("password").value;

            let confirmPassword =
                document.getElementById("confirmPassword").value;

            let message =
                document.getElementById("message");

            if (password !== confirmPassword) {

                message.innerText =
                    "Error: Passwords do not match!";

            } else {

                message.innerText =
                    "Registration successful!";

            }
        });
    </script>

</body>
</html>
"""

# Create temporary HTML file
temp_file = tempfile.NamedTemporaryFile(
    mode="w",
    suffix=".html",
    delete=False,
    encoding="utf-8"
)

temp_file.write(html_code)
temp_file.close()

driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open registration form
    driver.get(Path(temp_file.name).as_uri())

    # Enter password
    driver.find_element(
        By.ID, "password"
    ).send_keys("123456")

    # Enter different confirmation password
    driver.find_element(
        By.ID, "confirmPassword"
    ).send_keys("654321")

    # Click Register
    driver.find_element(
        By.ID, "submit"
    ).click()

    time.sleep(1)

    # Get validation message
    message = driver.find_element(
        By.ID, "message"
    ).text

    print("LAB TASK 3: PASSWORD CONFIRMATION")
    print("---------------------------------")
    print("Password: 123456")
    print("Confirm Password: 654321")
    print("Validation Message:", message)

    if message == "Error: Passwords do not match!":
        print("Test Passed: Mismatched passwords rejected.")
    else:
        print("Test Failed!")

finally:
    time.sleep(3)
    driver.quit()
    Path(temp_file.name).unlink(missing_ok=True)
