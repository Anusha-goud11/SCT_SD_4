import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL of the e-commerce website 
URL = "https://www.amazon.in/s?k=headphones"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
                  " AppleWebKit/537.36 (KHTML, like Gecko)"
                  " Chrome/117.0.0.0 Safari/537.36"
}
response = requests.get(URL, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
product_names = []
product_prices = []
product_ratings = []
for product in soup.find_all("div", {"data-component-type": "s-search-result"}):
    name = product.h2.text.strip() if product.h2 else "N/A"
    price = product.find("span", "a-price-whole")
    price = price.text.strip().replace(",", "") if price else "N/A"
    rating = product.find("span", class_="a-icon-alt")
    rating = rating.text.split(" ")[0] if rating else "N/A"
    product_names.append(name)
    product_prices.append(price)
    product_ratings.append(rating)
data = pd.DataFrame({
    "Product Name": product_names,
    "Price (₹)": product_prices,
    "Rating": product_ratings
})
data.to_csv("product_data.csv", index=False, encoding="utf-8")

print(" Data successfully scraped and saved to 'product_data.csv'")