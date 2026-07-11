from bot.client import get_client


def place_market_order(symbol, side, quantity):
    client = get_client()

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(
    f"Market Order Success | Symbol={symbol} | Side={side} | Quantity={quantity}"
)

        return order

    except Exception as e:
        print(f"Error: {e}")
        return None


def place_limit_order(symbol, side, quantity, price):
    client = get_client()

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.info(
    f"Limit Order Success | Symbol={symbol} | Side={side} | Quantity={quantity} | Price={price}"
)

        return order

    except Exception as e:
        print(f"Error: {e}")
        return None