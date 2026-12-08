import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/catalogue/sharp-objects_997/index.html"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("h1").get_text(strip=True)
price = soup.find("p", class_="price_color").get_text(strip=True)
availability = soup.find("p", class_="instock availability").get_text(strip=True)
rating_elements = soup.find("p", class_="star-rating")

rating=rating_elements.get("class")[1]

print("Book Title: ",title)
print("Book Price: ",price)
print("Book Availablity: ",availability)
print("Book Rating: ",rating)