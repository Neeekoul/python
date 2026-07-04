import argparse
import traceback

from client import BinanceFuturesClient


def validate(args):
    if args.side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if args.order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if args.quantity <= 0:
        raise ValueError("Quantity must be > 0")

    if args.order_type == "LIMIT" and args.price is None:
        raise ValueError("LIMIT order requires price")


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--order_type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate(args)

        print("\nORDER REQUEST")
        print(vars(args))

        client = BinanceFuturesClient()

        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\nSUCCESS")
        print(response)

    except Exception as e:
        print("\nFAILED")
        traceback.print_exc()


if __name__ == "__main__":
    main()