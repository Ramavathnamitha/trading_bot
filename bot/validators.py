def validate_side(side):
    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

def validate_order_type(order_type):
    if order_type.upper() not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise ValueError("Type must be MARKET / LIMIT / STOP_MARKET")

def validate_quantity(qty):
    if float(qty) <= 0:
        raise ValueError("Quantity must be > 0")

def validate_price(price, order_type):
    if order_type.upper() in ["LIMIT", "STOP_MARKET"] and price is None:
        raise ValueError("Price required for LIMIT / STOP_MARKET")