import unittest
from selenium import webdriver
from datetime import datetime

class MyScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_google_title(self):
        self.driver.get("https://www.google.com")

        # Check page title
        self.assertIn("Google", self.driver.title)

    def test_python_title(self):
        self.driver.get("https://www.python.org")

        # Check page title
        self.assertIn("Python", self.driver.title)

    def tearDown(self):

        # Check for test failures or errors
        result = self._outcome.result

        failed = (
            any(test == self for test, error in result.failures)
            or any(test == self for test, error in result.errors)
        )

        if failed:

            # Create timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = f"failure_{timestamp}.png"

            # Save screenshot
            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()