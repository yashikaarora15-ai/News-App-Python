import requests
import os

API_KEY = os.getenv("NEWS_API_KEY")

if not API_KEY:
    print("API key not found. Please set NEWS_API_KEY environment variable.")
    exit()

URL = "https://newsapi.org/v2/everything"

QUERY_MAP = {
    "1": "weather",
    "2": "sports",
    "3": "technology",
    "4": "business",
    "5": "entertainment"
}

while True:
    print("\nNews App")
    print("1. Weather")
    print("2. Sports")
    print("3. Technology")
    print("4. Business")
    print("5. Entertainment")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "0":
        print("Exiting News App. Bye!")
        break

    if choice not in QUERY_MAP:
        print("Invalid choice")
        continue

    params = {
        "q": QUERY_MAP[choice],
        "language": "en",
        "sortBy": "publishedAt",
        "apiKey": API_KEY
    }

    response = requests.get(URL, params=params)

    if response.status_code != 200:
        print("Failed to fetch news")
        continue

    data = response.json()

    print("\nTop Headlines:\n")
    for article in data.get("articles", [])[:5]:
        print("Title:", article.get("title"))
        print("Description:", article.get("description"))
        print("URL:", article.get("url"))
        print("-" * 50)
