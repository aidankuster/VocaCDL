from flask import Blueprint, request, render_template, jsonify

api_view = Blueprint("api", __name__)

@api_view.route('/api')
def api():
    return "Welcome to API backend"

@api_view.route('/api/process', methods=['POST'])
def process_data():
    data = request.get_json()
    album_title = data.get('title')
    album_artist = data.get('artist')
    return jsonify({'title': album_title, 'artist': album_artist})