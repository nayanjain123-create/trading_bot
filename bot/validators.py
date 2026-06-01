VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str):
    if not symbol:
        raise ValueError("Symbol cannot be empty")


def validate_side(side: str):
    if side.upper() not in VALID_SIDES:
        raise ValueError(
            f"Side must be one of {VALID_SIDES}"
        )


def validate_order_type(order_type: str):
    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Order type must be one of {VALID_ORDER_TYPES}"
        )


def validate_quantity(quantity: float):
    if quantity <= 0:
        raise ValueError(
            "Quantity must be greater than 0"
        )


def validate_price(price):
    if price is None:
        raise ValueError(
            "Price is required for LIMIT orders"
        )

    if float(price) <= 0:
        raise ValueError(
            "Price must be greater than 0"
        )
    
def validate_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None
):
    validate_symbol(symbol)
    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)

    if order_type.upper() == "LIMIT":
        validate_price(price)