from flask import Blueprint, request, render_template, jsonify
from mercapi import Mercapi
import sqlite3

api_view = Blueprint("api", __name__)

@api_view.route('/api')
def api():
    return "Welcome to API backend"

@api_view.route('/api/process', methods=['POST'])
async def process_data():
    data = request.get_json()
    album_id = data.get('id')
    album_title = data.get('title')
    album_artist = data.get('artist')
    search_term = album_artist + " " + album_title
    print(search_term)

    call_database(album_id, album_title, album_artist) 

    all_listings = []

    mercari_items = await fetch_mercari(search_term) or []
    for item in mercari_items:
        all_listings.append({
            "source": "Mercari",
            "title": item.name,
            "price": f"¥{item.price}",
            "image": item.thumbnails[0] if item.thumbnails else "../static/albumPlaceholder.jpg",
            "url": f"https://jp.mercari.com/item/{item.id_}"
        })

    return jsonify(all_listings)

async def fetch_mercari(search_term):
    try:
        m = Mercapi()
        search_results = await m.search(search_term)

        listings = []
        
        print(f'Found {search_results.meta.num_found} results')
        for i in range(3): # for now lets just return the first 3 results
            listings.append(search_results.items[i])

        return listings
    except:
        print("Error occurred in Mercari API.")


def call_database(id, title, artist):
    connection = sqlite3.connect('database.db')
    cursor = connection.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS searches (album_id TEXT PRIMARY_KEY, album_name TEXT, artist TEXT)''')
    connection.commit()

    search_query = '''
        INSERT INTO searches (album_id, album_name, artist)
        VALUES (?, ?, ?)
    '''

    cursor.execute(search_query, (id, title, artist))
    connection.commit();

    connection.close()
    