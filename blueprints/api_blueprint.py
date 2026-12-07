import traceback
from flask import Blueprint, jsonify
from clients.mercari_client import process_mercari
from clients.ebay_client import process_ebay
from clients.surugaya_client import process_surugaya

api_view = Blueprint("api", __name__)

@api_view.route('/api')
def api():
    return "Welcome to API backend"


@api_view.route('/api/process', methods=['POST'])
async def process_data():
    try:
        mercari_data = await process_mercari()
        ebay_data = await process_ebay()
        surugaya_data = await process_surugaya()

        listings = jsonify(mercari_data + ebay_data + surugaya_data)

        return listings
    except Exception as e:
        return jsonify({
            "error_type": type(e).__name__,
            "error_message": str(e),
            "traceback": traceback.format.exc()
        }), 500
