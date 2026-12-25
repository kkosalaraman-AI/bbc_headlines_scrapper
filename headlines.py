import requests
from bs4 import BeautifulSoup

# BBC News website
URL = "https://www.bbc.com/news"

# User-Agent header
headers = {"User-Agent": "Mozilla/5.0"}

# Fetch the webpage
page = requests.get(URL, headers=headers, timeout=10)

# Check the status code
if page.status_code == 200:

    # Parse the HTML content
    soup = BeautifulSoup(page.text, "html.parser")

    # Find all headlines
    items = soup.find_all("h2", attrs={"data-testid": "card-headline"})

    # Create an empty list
    headlines = []

    # Extract headline text and remove duplicates
    for item in items:
        headline = item.get_text(strip=True)

        if headline and headline not in headlines:
            headlines.append(headline)

    # Print the top 5 headlines
    for i, headline in enumerate(headlines[:5], 1):
        print(f"{i}. {headline}")

    # Handle fewer than 5 headlines
    if len(headlines) < 5:
        print("Fewer than 5 headlines found.")

else:
    print("Failed to fetch the webpage:", page.status_code)