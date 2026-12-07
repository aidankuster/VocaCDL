import asyncio
import traceback
from flask import Blueprint, jsonify, request
from clients.mercari_client import process_mercari
from clients.ebay_client import process_ebay
from clients.surugaya_client import process_surugaya

api_view = Blueprint("api", __name__)

@api_view.route('/api')
def api():
    return "Welcome to API backend"


@api_view.route('/api/process', methods=['POST'])
def process_data():
    try:
        data = request.get_json()
        async def fetch_all():
            return await asyncio.gather(
                process_mercari(data),
                process_ebay(data),
                process_surugaya(data)
            )

        mercari_data, ebay_data, surugaya_data = asyncio.run(fetch_all())

        return jsonify(mercari_data + ebay_data + surugaya_data)

    except Exception as e:
        return jsonify({
            "error_type": type(e).__name__,
            "error_message": str(e),
            "traceback": traceback.format_exc()
        }), 500
