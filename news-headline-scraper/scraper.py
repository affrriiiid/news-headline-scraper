import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://www.bbc.com/news"

# Send GET request
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:

    # Parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all h2 tags
    headlines = soup.find_all("h2")

    # Open text file
    with open("headlines.txt", "w", encoding="utf-8") as file:

        print("Top Headlines:\n")

        count = 1

        for headline in headlines:
            text = headline.get_text(strip=True)

            # Ignore empty headings
            if text:
                print(f"{count}. {text}")
                file.write(f"{count}. {text}\n")
                count += 1

    print("\nHeadlines saved to headlines.txt")

else:
    print("Failed to fetch webpage.")