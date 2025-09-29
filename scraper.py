import requests
from bs4 import BeautifulSoup
import time

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.5"
}

def get_product_details(product_url: str) -> dict:

    product_details = {"title": "Not Found", "price": "Not Found"}
    
    try:
        page = requests.get(product_url, headers=headers)
        page.raise_for_status() 

        soup = BeautifulSoup(page.content, "lxml")
        title_element = soup.find("span", attrs={"id": "productTitle"})
        if title_element:
            product_details["title"] = title_element.get_text().strip()
        price_symbol_element = soup.find("span", class_="a-price-symbol")
        price_whole_element = soup.find("span", class_="a-price-whole")
        price_fraction_element = soup.find("span", class_="a-price-fraction")

        if price_symbol_element and price_whole_element and price_fraction_element:
            currency = price_symbol_element.get_text().strip()
            price = f"{price_whole_element.get_text().strip()}{price_fraction_element.get_text().strip()}"
            product_details["price"] = f"{currency}{price}"
        
        return product_details

    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    return product_details
if __name__ == "__main__":
    product_url = input("Enter Amazon product URL: ")
    
    if "amazon." not in product_url and "amzn." not in product_url:
        print("Please enter a valid Amazon.com URL.")
    else:
        details = get_product_details(product_url)
        print("\n--- Product Details ---")
        print(f"Title: {details.get('title')}")
        print(f"Price: {details.get('price')}")