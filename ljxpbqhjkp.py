#!/usr/bin/env python3
"""
Web Scraper for Page Titles
This script uses BeautifulSoup to scrape the title of a webpage.
"""

import requests
from bs4 import BeautifulSoup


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
    # Example URLs to scrape (you can modify these)
    urls = [
        "https://www.python.org",
        "https://www.github.com",
        "https://stackoverflow.com"
    ]
    
    print("Web Page Title Scraper")
    print("=" * 30)
    
    for url in urls:
        print(f"\nScraping: {url}")
        title = scrape_page_title(url)
        print(f"Title: {title}")


if __name__ == "__main__":
    main()