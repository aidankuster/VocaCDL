import requests
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/search", methods=["POST"])

def handle_search():
    data = request.get_json()
    search_query = data.get('query')

    print(f"Received from JS:  {search_query}")

    return jsonify({"status": "success", "received": search_query})

if __name__ == "__main__":
    app.run(port=5000)

url = "https://vocadb.net/api/albums/names/"

response = requests.get(url)
contents = response.json()
print(contents)