import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://books.toscrape.com/catalogue/sharp-objects_997/index.html"

response = requests.get(url)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("h1").get_text(strip=True)

price=soup.find("p", class_="price_color").get_text(strip=True)

availability=soup.find("p",class_="instock availability").get_text(strip=True)

rating_element=soup.find("p",class_="star-rating")

rating=rating_element.get("class")[1]

product_info={}

table=soup.find("table",class_="table table-striped")
for row in table.find_all("tr"):
    key = row.find("th").get_text(strip=True)
    value = row.find("td").get_text(strip=True)
    product_info[key] = value

category = soup.select("ul.breadcrumb li a")[-1].get_text(strip=True)

description_element = soup.find("div",id="product_description")

if description_element:
    description = description_element.find_next_sibling("p").get_text(strip=True)
else:
    description = "No description available"

image_element = soup.find("div", class_="item active").find("img")
image_url = urljoin(url,image_element.get("src"))

print("Title:", title)
print("Price:", price)
print("Rating:", rating)
print("Availability", availability)
print("UPC:", product_info.get("UPC"))
print("Category:", category)
print("Description:", description)
print("Image URL:", image_url)