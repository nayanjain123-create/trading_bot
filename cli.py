import argparse

from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.validators import validate_order

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--symbol",
        required=True
    )

    parser.add_argument(
        "--side",
        required=True
    )

    parser.add_argument(
        "--type",
        required=True
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float
    )

    parser.add_argument(
        "--price",
        type=float
    )

    return parser.parse_args()

def main():
    args = parse_args()

    try:

        validate_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        client = (
            BinanceFuturesClient()
            .get_client()
        )

        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side.upper(),
            order_type=args.type.upper(),
            quantity=args.quantity,
            price=args.price
        )

        print("\n===== ORDER SUMMARY =====")

        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")

        if args.price:
            print(f"Price: {args.price}")

        print("\n===== RESPONSE =====")

        print(
            f"Order ID: "
            f"{response.get('orderId')}"
        )

        print(
            f"Status: "
            f"{response.get('status')}"
        )

        print(
            f"Executed Qty: "
            f"{response.get('executedQty')}"
        )

        print("\nSUCCESS")

    except Exception as e:
        print(f"\nERROR: {e}")

if __name__ == "__main__":
    main()