import requests
import time
import hmac
import hashlib
from config import API_KEY, SECRET_KEY, BASE_URL


def _get_timestamp():
    return str(int(time.time() * 1000))


def _sign(payload):
    payload['timestamp'] = _get_timestamp()
    sorted_keys = sorted(payload.keys())
    total_params = "&".join(f"{k}={payload[k]}" for k in sorted_keys)

    signature = hmac.new(
        SECRET_KEY.encode(),
        total_params.encode(),
        hashlib.sha256
    ).hexdigest()

    headers = {
        'RST-API-KEY': API_KEY,
        'MSG-SIGNATURE': signature,
        'Content-Type': 'application/x-www-form-urlencoded'
    }

    return headers, total_params


def get_ticker():
    url = f"{BASE_URL}/v3/ticker"
    params = {'timestamp': _get_timestamp()}
    return requests.get(url, params=params).json()


def place_order(pair, side, quantity):
    url = f"{BASE_URL}/v3/place_order"

    payload = {
        "pair": pair,
        "side": side,
        "type": "MARKET",
        "quantity": str(quantity)
    }

    headers, data = _sign(payload)
    return requests.post(url, headers=headers, data=data).json()