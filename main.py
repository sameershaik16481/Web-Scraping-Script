# web_scraper.py

import requests
from bs4 import BeautifulSoup
import time

# Function to fetch HTML content with retry mechanism
def fetch_html(url, retries=3, delay=2):
    """
    Fetch HTML content from a URL with retries in case of errors.

    :param url: URL to fetch
    :param retries: Number of retry attempts
    :param delay: Delay between retries in seconds
    :return: HTML content or None if failed
    """
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=10)  # timeout in seconds
            response.raise_for_status()  # Raise HTTPError for bad responses
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Attempt {attempt + 1} failed: {e}")
            time.sleep(delay)
    print("Failed to fetch the page after several attempts.")
    return None

# Function to parse HTML and extract data
def parse_html(html):
    """
    Parse HTML using BeautifulSoup and extract clean data.

    :param html: HTML content
    :return: List of extracted items
    """
    soup = BeautifulSoup(html, 'html.parser')

    # Example: Extract all article titles from a blog
    articles = soup.find_all(input())  # change selector as needed
    clean_data = []

    for article in articles:
        text = article.get_text(strip=True)  # Remove leading/trailing spaces
        if text:  # Only add if text is not empty
            clean_data.append(text)
    
    return clean_data

# Main script
if __name__ == "__main__":
    url = "https://fullstack-preparation.vercel.app/"  # Replace with your target URL

    html_content = fetch_html(url)
    if html_content:
        data = parse_html(html_content)
        print("Extracted Data:")
        for item in data:
            print("-", item)
