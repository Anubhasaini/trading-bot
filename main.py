import argparse
import logging

# Logging setup
logging.basicConfig(filename='app.log', level=logging.INFO)

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        print("\n--- Order Summary ---")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")

        # Dummy response (API skip)
        response = {
            "orderId": 12345,
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": price if price else "market price"
        }

        print("\n--- Order Response ---")
        print(response)

        logging.info(f"Order Success: {response}")

        print("\nOrder placed successfully ✅")

    except Exception as e:
        print("Error:", e)
        logging.error(str(e))


# CLI input
parser = argparse.ArgumentParser()

parser.add_argument('--symbol', required=True)
parser.add_argument('--side', required=True)
parser.add_argument('--type', required=True)
parser.add_argument('--quantity', type=float, required=True)
parser.add_argument('--price', type=float)

args = parser.parse_args()

# Call function
place_order(args.symbol, args.side, args.type, args.quantity, args.price)