import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        # Verify page title
        self.assertIn("Google", self.driver.title)

    def tearDown(self):

        # Check whether the test failed
        result = self._outcome.result

        failed = (
            any(test == self for test, error in result.failures)
            or any(test == self for test, error in result.errors)
        )

        if failed:
            # Generate timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            filename = f"failure_screenshot_{timestamp}.png"

            # Save screenshot
            self.driver.save_screenshot(filename)

            print("Failure screenshot saved:", filename)

        self.driver.quit()


if __name__ == "__main__":
    unittest.main()