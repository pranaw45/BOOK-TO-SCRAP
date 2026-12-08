
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
from pathlib import Path

url = "https://books.toscrape.com/catalogue/page-1.html"

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_data = []

for book in books:

    title = book.find("h3").find("a").get("title")

    price = book.find("p", class_="price_color").get_text(strip=True)

    rating_element = book.find("p", class_="star-rating")
    rating = rating_element.get("class")[1]

    availability = book.find(
        "p", class_="instock availability"
    ).get_text(strip=True)

    link = book.find("h3").find("a").get("href")
    product_url = urljoin(url, link)

    book_data.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Availability": availability,
        "Product_URL": product_url
    })

df = pd.DataFrame(book_data)

print(df)
print("\nTotal books collected:", len(df))

output_path = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "raw"
    / "books_page1.csv"
)

output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nDataset saved successfully!")
print("Saved location:", output_path)
