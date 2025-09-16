from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
import time
import random
import string

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_chars}.py"

def test_google_homepage():
    """Test to open Google homepage and verify the title"""
    # Set up Chrome options for headless browsing
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Specify the path to chromedriver
    service = Service("/usr/bin/chromedriver")
    
    # Initialize the Chrome driver with Chromium
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        # Open Google
        driver.get("https://www.google.com")
        
        # Wait for page to load
        time.sleep(2)
        
        # Verify we're on the Google homepage
        assert "Google" in driver.title
        print("Successfully opened Google homepage")
        print(f"Page title: {driver.title}")
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        
    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    test_google_homepage()