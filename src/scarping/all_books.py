import requests 
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
from pathlib import Path

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

book_data=[]

for page in range(1,51):

    url=base_url.format(page)

    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")
    print("Books on this page:", len(books))

    for book in books:

        title=book.find("h3").find("a").get("title")

        price=book.find("p",class_="price_color").get_text(strip=True)

        rating_elements=book.find("p",class_="star-rating")
        rating=rating_elements.get("class")[1]

        availability=book.find("p",class_="instock availability").get_text(strip=True)

        link=book.find("h3").find("a").get("href")
        product_url=urljoin(url,link)

        book_data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Product_URL":product_url
        })

    print("Page",page,"completed. Books collected:",len(book_data))


df=pd.DataFrame(book_data)

print("\nTotal book collected:",len(df))

output_path = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "raw"
    / "all_books.csv"
)

output_path = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "raw"
    / "all_books.csv"
)

output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("\nDataset saved successfully!")
print("Saved location:", output_path)