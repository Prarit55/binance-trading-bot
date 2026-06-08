import time
import hmac
import hashlib
import requests
from bot.logging_config import logger
import os

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str):
        if not api_key or not api_secret:
            logger.error("API Key or Secret missing from environment configuration.")
            raise ValueError("API credentials must be provided.")
        self.api_key = api_key
        self.api_secret = api_secret
        self.headers = {"X-MBX-APIKEY": self.api_key}

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def send_signed_request(self, method: str, endpoint: str, params: dict = None) -> dict:
        if params is None:
            params = {}
        
        # Add required timestamp synchronization
        params["timestamp"] = int(time.time() * 1000)
        
        # Create query string and sign it
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = self._generate_signature(query_string)
        query_string += f"&signature={signature}"

        url = f"{self.BASE_URL}{endpoint}?{query_string}"
        logger.info(f"Sending {method} request to {endpoint} with params: {list(params.keys())}")

        try:
            response = requests.request(method, url, headers=self.headers, timeout=10)
            response_json = response.json()
            
            if response.status_code != 200:
                logger.error(f"API Error Response ({response.status_code}): {response_json}")
                response.raise_for_status()
                
            return response_json
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error encountered during API call: {e}")
            raise