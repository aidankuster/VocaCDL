from mercapi import Mercapi

async def process_mercari(data):

    album_title = data.get('title')
    album_artist = data.get('artist')

    search_term = album_artist + " " + album_title
    # print(search_term)

    listings = []

    mercari_items = await fetch_mercari(search_term) or []

    for item in mercari_items:
        # URLs differ depending on if item is sold by an individual vs a business
        if len(item.id_) < 22:
            base_url = "https://jp.mercari.com/item/"
        else:
            base_url = "https://jp.mercari.com/shops/product/"

        listings.append({
            "source": "Mercari",
            "title": item.name,
            "price": f"¥{item.price}",
            "image": item.thumbnails[0] if item.thumbnails else "../static/albumPlaceholder.jpg",
            "url": f"{base_url}{item.id_}"
        })

    return listings

async def fetch_mercari(search_term):
    try:
        m = Mercapi()
        search_results = await m.search(search_term)

        listings = []
        
        # print(f'Mercari: Found {search_results.meta.num_found} results')
        for i in range(20): # for now lets just return the first 20 results
            listings.append(search_results.items[i])

        return listings
    except Exception as e:
        print(f"Error occurred in Mercari API: {e}")


"""def call_database(id, title, artist):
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

    connection.close()"""