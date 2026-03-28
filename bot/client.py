import os
import time
import hmac
import hashlib
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

load_dotenv()


class BinanceClient:
    """Simple client for Binance Futures Testnet."""

    def __init__(self):
        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")
        self.base_url = os.getenv("BASE_URL", "https://testnet.binancefuture.com")

        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY and API_SECRET must be set in .env file")

        # sync with server time to avoid -1021 errors
        self.time_offset = self._get_time_offset()

    def _get_time_offset(self):
        """Calculate the difference between local time and server time."""
        url = f"{self.base_url}/fapi/v1/time"
        server_time = requests.get(url).json()["serverTime"]
        local_time = int(time.time() * 1000)
        return server_time - local_time

    def _sign(self, params):
        """Add timestamp and HMAC-SHA256 signature to params."""
        params = {k: str(v) for k, v in params.items()}
        params["timestamp"] = str(int(time.time() * 1000) + self.time_offset)
        query = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(), query.encode(), hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, **params):
        """Place a futures order via REST API."""
        params = self._sign(params)
        headers = {"X-MBX-APIKEY": self.api_key}
        url = f"{self.base_url}/fapi/v1/order"

        resp = requests.post(url, headers=headers, params=params)
        if resp.status_code != 200:
            error = resp.json()
            raise Exception(f"Binance API error {error.get('code')}: {error.get('msg')}")
        return resp.json()

