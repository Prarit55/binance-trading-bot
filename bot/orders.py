import time
from bot.client import BinanceFuturesClient
from bot.logging_config import logger

class OrderManager:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client

    def place_order(self, validated_data: dict) -> dict:
        endpoint = "/fapi/v1/order"
        
        payload = {
            "symbol": validated_data["symbol"],
            "side": validated_data["side"],
            "type": validated_data["order_type"],
            "quantity": validated_data["quantity"],
        }
        
        if validated_data["order_type"] == "LIMIT":
            payload["price"] = validated_data["price"]
            payload["timeInForce"] = "GTC"

        logger.info(f"Executing order submission structure for {payload['symbol']}")
        response = self.client.send_signed_request("POST", endpoint, payload)

        # MARKET orders should fill immediately — poll once if still NEW
        if validated_data["order_type"] == "MARKET" and response.get("status") == "NEW":
            time.sleep(1)
            response = self.client.send_signed_request("GET", endpoint, {
                "symbol": validated_data["symbol"],
                "orderId": response["orderId"]
            })

        return response