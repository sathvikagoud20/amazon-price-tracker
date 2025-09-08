import requests
from bs4 import BeautifulSoup
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
}

def get_amazon_price(url):
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.content, "html.parser")
        
        price_tag = soup.find("span", class_="a-price-whole")
        if price_tag:
            price_text = price_tag.get_text().replace(",", "").strip()
            price_number = re.findall(r"\d+", price_text)
            if price_number:
                return float("".join(price_number))
        return None
    except Exception as e:
        print("Error in scraping:", e)
        return None
