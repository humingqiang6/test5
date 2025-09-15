import requests
from bs4 import BeautifulSoup
import random
import string
import time

def generate_random_filename(length=10):
    """Generate a random filename with .py extension"""
    letters = string.ascii_lowercase
    random_name = ''.join(random.choice(letters) for i in range(length))
    return f"{random_name}.py"

def scrape_page_title(url):
    """Scrape the title of a webpage"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        title = soup.find('title')
        return title.text.strip() if title else "No title found"
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"

def main():
    # Example URLs to scrape
    urls = [
        "https://www.python.org",
        "https://www.github.com",
        "https://httpbin.org/html",  # A test site that should work
        "https://www.google.com"
    ]
    
    print("Scraping page titles:")
    print("-" * 40)
    
    results = []
    for url in urls:
        print(f"Scraping {url}...")
        title = scrape_page_title(url)
        results.append(f"{url}: {title}")
        print(f"{url}: {title}")
        # Be respectful - add a small delay between requests
        time.sleep(1)
    
    # Save results to a file
    output_filename = "scraped_titles.txt"
    with open(output_filename, "w") as f:
        for result in results:
            f.write(result + "\n")
    
    print(f"\nResults saved to {output_filename}")

if __name__ == "__main__":
    # Generate a random filename
    filename = generate_random_filename()
    print(f"Script is running from file: {filename}")
    main()