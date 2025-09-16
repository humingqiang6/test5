#!/usr/bin/env python3
"""
Web Scraper for Page Titles
This script uses BeautifulSoup to scrape the title of a webpage.
"""

import requests
from bs4 import BeautifulSoup
import random
import string


def generate_random_filename(length=8):
    """Generate a random filename with .py extension"""
    chars = string.ascii_lowercase + string.digits
    random_name = ''.join(random.choice(chars) for _ in range(length))
    return f"{random_name}.py"


def scrape_page_title(url):
    """Scrape and return the title of a webpage"""
    try:
        # Send GET request to the URL
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract the title
        title = soup.title.string if soup.title else "No title found"
        return title.strip()
    
    except requests.RequestException as e:
        return f"Error fetching the webpage: {e}"
    except Exception as e:
        return f"Error parsing the webpage: {e}"


def main():
    # Example URL to scrape (you can change this)
    url = "https://www.python.org"
    
    print(f"Scraping title from: {url}")
    title = scrape_page_title(url)
    print(f"Page Title: {title}")
    
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Random filename generated: {filename}")


if __name__ == "__main__":
    main()