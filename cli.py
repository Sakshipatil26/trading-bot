import argparse
from bot.client import MockBinanceClient
from bot.orders import OrderService
from bot.validators import *
from bot.logging_config import setup_logger

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Mock Binance Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)

        client = MockBinanceClient()
        order_service = OrderService(client)

        order = order_service.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n✅ ORDER SUCCESS")
        print("Symbol:", order["symbol"])
        print("Order ID:", order["orderId"])
        print("Status:", order["status"])
        print("Executed Qty:", order["executedQty"])
        print("Avg Price:", order["avgPrice"])

    except Exception as e:
        print("\n❌ ORDER FAILED:", str(e))

if __name__ == "__main__":
    main()