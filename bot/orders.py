import logging

class OrderService:

    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logging.info(f"Request: {symbol} {side} {order_type} qty={quantity} price={price}")

            response = self.client.create_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )

            logging.info(f"Response: {response}")
            return response

        except Exception as e:
            logging.error(f"Error placing order: {str(e)}")
            raise