from binance.enums import *
from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(
    client,
    symbol,
    side,
    quantity
):
    try:

        logger.info(
            f"MARKET ORDER REQUEST | "
            f"symbol={symbol} "
            f"side={side} "
            f"qty={quantity}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_MARKET,
            quantity=quantity
        )

        logger.info(
    f"MARKET ORDER RESPONSE | {response}"
        )

        order_details = client.futures_get_order(
            symbol=symbol,
            orderId=response["orderId"]
        )

        logger.info(
            f"MARKET ORDER DETAILS | {order_details}"
        )

        return order_details

    except Exception as e:
        logger.error(str(e))
        raise

def place_limit_order(
    client,
    symbol,
    side,
    quantity,
    price
):
    try:

        logger.info(
            f"LIMIT ORDER REQUEST | "
            f"symbol={symbol} "
            f"side={side} "
            f"qty={quantity} "
            f"price={price}"
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=FUTURE_ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

        logger.info(
    f"LIMIT ORDER RESPONSE | {response}"
        )

        order_details = client.futures_get_order(
            symbol=symbol,
            orderId=response["orderId"]
        )

        logger.info(
            f"LIMIT ORDER DETAILS | {order_details}"
        )

        return order_details

    except Exception as e:
        logger.error(str(e))
        raise

def place_order(
    client,
    symbol,
    side,
    order_type,
    quantity,
    price=None
):
    if order_type.upper() == "MARKET":
        return place_market_order(
            client,
            symbol,
            side,
            quantity
        )

    elif order_type.upper() == "LIMIT":
        return place_limit_order(
            client,
            symbol,
            side,
            quantity,
            price
        )

    raise ValueError(
        f"Unsupported order type: {order_type}"
    )