"""
Selenium test to open Google
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
import time

def test_open_google():
    # Set up Firefox options for headless mode
    options = Options()
    options.add_argument("--headless")
    
    # Initialize the Firefox driver
    driver = webdriver.Firefox(options=options)
    
    try:
        # Open Google
        driver.get("https://www.google.com")
        
        # Wait for page to load
        time.sleep(3)
        
        # Verify we're on Google by checking the title
        assert "Google" in driver.title
        print("Successfully opened Google!")
        
        # Find the search box and verify it exists
        search_box = driver.find_element(By.NAME, "q")
        assert search_box.is_displayed()
        print("Search box found!")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        
    finally:
        # Close the browser
        driver.quit()

if __name__ == "__main__":
    test_open_google()