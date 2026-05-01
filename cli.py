import os
import click
import logging
from orders import place_market_order, place_limit_order

os.makedirs("logs", exist_ok=True)

# Setup logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order_type", required=True)
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)

def run(symbol, side, order_type, quantity, price):
    try:
        print("\n📌 Order Summary")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price}")

        logging.info(f"Request: {symbol}, {side}, {order_type}, {quantity}, {price}")

        if order_type == "MARKET":
            order = place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            if not price:
                raise ValueError("Price required for LIMIT order")

            order = place_limit_order(symbol, side, quantity, price)

        else:
            raise ValueError("Invalid order type")

        if "orderId" in order:
            print("\n✅ Order Success")
            print(f"Order ID: {order['orderId']}")
            print(f"Status: {order['status']}")
            print(f"Executed Qty: {order['executedQty']}")

            logging.info(f"Response: {order}")

        else:
            print("\n❌ Order Failed")
            print(order)
            logging.error(order)

    except Exception as e:
        print("\n❌ Error:", str(e))
        logging.error(str(e))


if __name__ == "__main__":
    run()
