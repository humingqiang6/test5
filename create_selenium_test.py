import random
import string
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_chars = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"selenium_test_{random_chars}.py"

def create_selenium_test():
    """Create and save a Selenium test script that opens Google"""
    # Test script content
    test_content = '''"""
Selenium Test Script - Open Google
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

def test_open_google():
    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Initialize the Chrome driver
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # Open Google
        driver.get("https://www.google.com")
        
        # Wait for page to load
        time.sleep(2)
        
        # Verify we're on Google by checking the title
        assert "Google" in driver.title
        print("Successfully opened Google!")
        print(f"Page title: {driver.title}")
        
        # Find the search box
        search_box = driver.find_element(By.NAME, "q")
        if search_box:
            print("Search box found successfully!")
        
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Close the driver
        driver.quit()

if __name__ == "__main__":
    test_open_google()
'''
    
    # Generate random filename
    filename = generate_random_filename()
    
    # Write the test content to the file
    with open(filename, 'w') as file:
        file.write(test_content)
    
    print(f"Created Selenium test script: {filename}")
    return filename

if __name__ == "__main__":
    filename = create_selenium_test()
    print(f"Your randomly named Selenium test has been saved as: {filename}")