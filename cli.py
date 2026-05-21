import argparse
from bot.logging_config import setup_logger
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type


# Create argument parser
parser = argparse.ArgumentParser()

# CLI arguments
parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

# Read arguments
args = parser.parse_args()
setup_logger()


try:

    # Validate inputs
    side = validate_side(args.side)

    order_type = validate_order_type(args.type)

    # LIMIT order must have price
    if order_type == "LIMIT" and args.price is None:

        raise ValueError("LIMIT order requires --price")

    # Create Binance client
    client = get_client()

    # Place order
    response = place_order(
        client=client,
        symbol=args.symbol.upper(),
        side=side,
        order_type=order_type,
        quantity=args.quantity,
        price=args.price
    )

    # Print success output
    print("\n========== ORDER SUCCESS ==========")
    print(f"Symbol        : {response.get('symbol')}")
    print(f"Side          : {response.get('side')}")
    print(f"Order Type    : {response.get('type')}")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print("===================================")

except Exception as e:

    print("Error:", str(e))