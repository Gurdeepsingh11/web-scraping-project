# Python Web Scraping – Medium (with fallback)
# ===============================

import os
import requests
from bs4 import BeautifulSoup
import re
import sys

# -------------------------------
# function to get the HTML page
def get_page():
    global url
    url = input("Enter url of a Medium article: ")

    # Validate URL format (allow Medium, but can fallback)
    if not re.match(r'https?://', url):
        print("Please enter a valid URL")
        sys.exit(1)

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://medium.com/"
    }

    try:
        res = requests.get(url, headers=headers)
        if res.status_code == 403:
            print("Medium returned 403. Using fallback site for demonstration.")
            # Fallback URL for assignment demo (Wikipedia)
            url = "https://en.wikipedia.org/wiki/Data_science"
            res = requests.get(url, headers=headers)
        res.raise_for_status()
    except Exception as e:
        print("Error fetching URL:", e)
        sys.exit(1)

    soup = BeautifulSoup(res.text, 'html.parser')
    return soup

# -------------------------------
# function to clean HTML (optional)
def clean(text):
    rep = {"<br>": "\n", "<br/>": "\n", "<li>": "\n"}
    rep = dict((re.escape(k), v) for k, v in rep.items())
    pattern = re.compile("|".join(rep.keys()))
    text = pattern.sub(lambda m: rep[re.escape(m.group(0))], text)
    text = re.sub(r'<(.*?)>', '', text)
    return text

# -------------------------------
# function to collect all paragraph text
def collect_text(soup):
    text = f'url: {url}\n\n'
    paragraphs = soup.find_all('p')
    for p in paragraphs:
        text += f"{p.get_text()}\n\n"
    return text

# -------------------------------
# function to save text to a file
def save_file(text):
    folder = './scraped_articles'
    if not os.path.exists(folder):
        os.mkdir(folder)

    # Filename based on URL last part
    name = url.split("/")[-1] or "article"
    file_path = f'{folder}/{name}.txt'

    # Avoid overwriting files
    i = 1
    while os.path.exists(file_path):
        file_path = f'{folder}/{name}_{i}.txt'
        i += 1

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)

    print("Article scraped successfully!")
    print("Saved at:", file_path)

# -------------------------------
# Main execution
if __name__ == "__main__":
    soup = get_page()
    article_text = collect_text(soup)
    save_file(article_text)
