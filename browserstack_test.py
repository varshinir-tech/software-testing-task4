from selenium.webdriver import Remote
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

# BrowserStack credentials
USERNAME = "varshinir_VWQgIS"
ACCESS_KEY = "74WkvCpxWLKSsoVAZuVj"

# BrowserStack URL
URL = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"

# Browser options
options = Options()

caps = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "bstack:options": {
        "os": "Windows",
        "osVersion": "11",
        "sessionName": "BrowserStack Login Test"
    }
}

for key, value in caps.items():
    options.set_capability(key, value)

# Open browser
driver =Remote(
    command_executor=URL,
    options=options
)

# Open demo login page
driver.get("https://practicetestautomation.com/practice-test-login/")

# Enter username
driver.find_element(By.ID, "username").send_keys("student")

# Enter password
driver.find_element(By.ID, "password").send_keys("Password123")

# Click login
driver.find_element(By.ID, "submit").click()

# Wait
time.sleep(15)

# Print title
print(driver.title)

# Close browser
driver.quit()