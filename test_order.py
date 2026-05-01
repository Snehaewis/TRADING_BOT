import time
from orders import client, place_market_order   # ✅ IMPORT FIRST

order = place_market_order("BTCUSDT", "BUY", 0.001)
print("Placed:", order)

if "orderId" in order:
    time.sleep(2)

    status = client.futures_get_order(
        symbol="BTCUSDT",
        orderId=order["orderId"]
    )

    print("Updated Status:", status)
else:
    print("Order failed:", order)
