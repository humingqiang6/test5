#!/usr/bin/env python3
"""
Web Scraper for Page Titles
Uses BeautifulSoup to scrape titles from web pages.
"""

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError as e:
    print(f"Missing required library: {e}")
    print("Please install requirements using: pip install requests beautifulsoup4")
    sys.exit(1)

from urllib.parse import urljoin, urlparse
import sys

def scrape_page_title(url):
    """
    Scrape the title of a webpage.
    
    Args:
        url (str): The URL of the webpage.
        
    Returns:
        str: The title of the page or an error message.
    """
    try:
        # Add headers to mimic a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Send GET request to the URL
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract the title
        title_tag = soup.find('title')
        if title_tag:
            return title_tag.get_text().strip()
        else:
            return "No title found"
            
    except requests.exceptions.RequestException as e:
        return f"Error fetching page: {str(e)}"
    except Exception as e:
        return f"Error parsing page: {str(e)}"

def main():
    """Main function to demonstrate the scraper."""
    # Example URLs to scrape
    urls = [
        "https://www.python.org",
        "https://example.com",
        "https://www.github.com"
    ]
    
    print("Page Title Scraper")
    print("=" * 50)
    
    for url in urls:
        print(f"URL: {url}")
        title = scrape_page_title(url)
        print(f"Title: {title}")
        print("-" * 30)
    
    # If command line arguments are provided, scrape those URLs instead
    if len(sys.argv) > 1:
        print("\nScraping command line URLs:")
        print("=" * 50)
        for url in sys.argv[1:]:
            print(f"URL: {url}")
            title = scrape_page_title(url)
            print(f"Title: {title}")
            print("-" * 30)

if __name__ == "__main__":
    main()