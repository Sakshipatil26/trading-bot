import random
import time

class MockBinanceClient:

    def create_order(self, symbol, side, order_type, quantity, price=None):
        time.sleep(1)

        order_id = random.randint(100000, 999999)

        response = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "orderId": order_id,
            "executedQty": quantity if order_type == "MARKET" else "0",
            "avgPrice": str(price) if price else "0",
        }

        return response