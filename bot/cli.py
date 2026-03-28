import argparse
import logging

from bot.logging_config import setup_logging
from bot.validators import validate_inputs
from bot.client import BinanceClient
from bot.orders import create_order

logger = logging.getLogger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Price (required for LIMIT orders)")

    return parser.parse_args()


def main():
    setup_logging()
    args = parse_args()

    try:
        # validate user input
        validate_inputs(args.side, args.order_type, args.quantity, args.price)

        # init client
        client = BinanceClient()

        # place the order
        response = create_order(
            client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )

        # print a clean summary
        print("\n✅ Order placed successfully!")
        print(f"   Symbol:    {response.get('symbol')}")
        print(f"   Side:      {response.get('side')}")
        print(f"   Type:      {response.get('type')}")
        print(f"   Order ID:  {response.get('orderId')}")
        print(f"   Status:    {response.get('status')}")
        print(f"   Executed Qty: {response.get('executedQty')}")
        print()

    except ValueError as e:
        logger.error("Validation error: %s", e)
        print(f"\n❌ Input error: {e}\n")

    except Exception as e:
        logger.error("Something went wrong: %s", e)
        print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
