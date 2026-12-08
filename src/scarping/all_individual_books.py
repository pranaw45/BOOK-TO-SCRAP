import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
from pathlib import Path

project_path =Path(__file__).resolve().parents[2]
input_path=project_path / "data" / "raw" / "all_books.csv"

books_df=pd.read_csv(input_path)
book_data=[]

for index, book in books_df.iterrows():

    url=book["Product_URL"]
    response=requests.get(url)
    response.raise_for_status()

    soup=BeautifulSoup(response.text, "html.parser")

    title=soup.find("h1").get_text(strip=True)
    price=soup.find("p", class_="price_color").get_text(strip=True)
    availability=soup.find("p", class_="instock availability").get_text(strip=True)
    rating_elements=soup.find("p",class_="star-rating")
    rating=rating_elements.get("class")[1]

    product_info={}

    table=soup.find("table", class_="table table-striped")

    for row in table.find_all("tr"):
        key=row.find("th").get_text(strip=True)
        value=row.find("td").get_text(strip=True)
        product_info[key]=value

    category=soup.select("ul.breadcrumb li a")[-1].get_text(strip=True)

    description_element=soup.find("div", id="product_description")

    if description_element:
        description=description_element.find_next_sibling("p").get_text(strip=True)
    else:
        description="No description available"

    image_elements = soup.find("div",class_="item active").find("img")
    image_url=urljoin(url, image_elements.get("src"))

    book_data.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Availability": availability,
        "Product_URL": url,
        "UPC": product_info.get("UPC"),
        "Category": category,
        "Description": description,
        "Image_URL": image_url
    })

    print("Completed:",index + 1,"/", len(books_df))

df=pd.DataFrame(book_data)

output_path = (project_path / "data" / "processed" / "complete_books.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

print("\nTotal books collected:", len(df))
print("Dataset saved successfully!")
print("Saved location:", output_path)