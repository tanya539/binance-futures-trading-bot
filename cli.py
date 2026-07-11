import typer
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_order_type

app = typer.Typer()


@app.command()
def trade():
    symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
    side = validate_side(input("BUY or SELL: "))
    order_type = validate_order_type(input("MARKET or LIMIT: "))
    quantity = float(input("Quantity: "))

    if order_type == "MARKET":
        result = place_market_order(symbol, side, quantity)
    else:
        price = float(input("Price: "))
        result = place_limit_order(symbol, side, quantity, price)

    print("\n===== ORDER RESULT =====")
    print(result)


if __name__ == "__main__":
    app()