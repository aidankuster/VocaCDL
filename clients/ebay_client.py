import requests
from flask import request
import os, time
from dotenv import load_dotenv

load_dotenv()

class EbayBrowseClient:
    def __init__(self):
        self.client_id = os.getenv("EBAY_CLIENT_ID")
        self.client_secret = os.getenv("EBAY_CLIENT_SECRET")
        self.env = os.getenv("EBAY_ENV", "production").lower()

        if not self.client_id or not self.client_secret:
            return ValueError("Missing EBAY_CLIENT_ID or EBAY_CLIENT_SECRET")

        self.base_url = "https://api.ebay.com"

        # private
        self._access_token = None
        self._token_expires_at = 0

    def _get_token(self):
        if self._access_token and time.time() < (self._token_expires_at - 300):
            return self._access_token

        url = f"{self.base_url}/identity/v1/oauth2/token"
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {
            "grant_type": "client_credentials",
            "scope": "https://api.ebay.com/oauth/api_scope"
        }

        response = requests.post(
            url,
            headers=headers,
            data=data,
            auth=(self.client_id, self.client_secret),
            timeout=10
        )
        response.raise_for_status()
        token_data = response.json()

        # cache token
        self._access_token = token_data["access_token"]
        expires_in = token_data.get("expires_in", 7200)
        self._token_expires_at = time.time() + expires_in

        return self._access_token

    def search_items(self, query, limit=5, marketplace="EBAY_US"):
        token = self._get_token()
        # print("TOKEN IS: ", token)

        url = f"{self.base_url}/buy/browse/v1/item_summary/search"

        headers = {
            "Authorization": f"Bearer {token}",
            "X-EBAY-C-MARKETPLACE-ID": marketplace,
            "Content-Type": "application/json"
        }

        params = {"q": query, "limit": limit}

        response = requests.get(url, headers=headers, params=params, timeout=10)
        
        if not response.ok:
            print("Sent Headers:", response.request.headers)
            print("Error Body:", response.text)

        return response.json()

    def usd_to_yen(self, price):
        return int(price * 160.33)



async def process_ebay():
    client = EbayBrowseClient()

    data = request.get_json()
    album_id = data.get('id')
    album_title = data.get('title')
    album_artist = data.get('artist')

    search_term = album_artist + " " + album_title

    listings = []

    cds = client.search_items(query=search_term, limit=3)
    print("EBAY FOUND THIS MANY RESULTS: ", len(cds))
    
    for item in cds.get("itemSummaries", []):
        yen = client.usd_to_yen(float(item['price']['value']))

        listings.append({
            "source": "eBay",
            "title": item['title'],
            "price": f"¥{yen}",
            "image": item['image']['imageUrl'],
            "url": item['itemWebUrl']
        })
        
    return listings
