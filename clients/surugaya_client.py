from flask import request
from curl_cffi import requests
from curl_cffi.requests import AsyncSession
from bs4 import BeautifulSoup
from urllib.parse import quote

async def process_surugaya(data):
    album_id = data.get('id')
    album_title = data.get('title')
    album_artist = data.get('artist')

    search_term = quote(album_artist + " " + album_title)

    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.suruga-ya.com/en",
    }

    try:
        async with AsyncSession(impersonate="chrome") as session:
            response = await session.get(url, headers=headers, timeout=15)
            response.raise_for_status()
    

            soup = BeautifulSoup(response.text, "html.parser")
            products = soup.find(id='products')

            listings = []

            for product in products.find_all(recursive=False)[:-1][:3]:
                name = product.find_all("h3")
                if name:
                    name = name[0].get_text()
                    name = name[1:-2]

                price = product.find("div", class_="price-new")
                if price:
                    price =  ("¥" + price.get_text(strip=True)[:-3])
                else:
                    price = "[OUT OF STOCK]"

                image = product.find_all("img")
                if image:
                    image = image[0]
                    image = image.get("src")
                else:
                    image = None

                url = product.find("a", class_="")
                if url:
                    url = "https://suruga-ya.com" + url.get("href")
                else:
                    url = ""

                listings.append({
                        "source": "suruga-ya.com",
                        "title": name,
                        "price": price,
                        "image": image,
                        "url": url
                    })

            return listings
    except Exception as e:
        print(f"Surugaya blocked/failed: {e}")
        return []