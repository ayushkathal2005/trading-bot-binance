import logging

logger = logging.getLogger(__name__)


def create_order(client, symbol, side, order_type, quantity, price=None):
    """Build order params and place the order via the client."""
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        params["timeInForce"] = "GTC"
        params["price"] = price

    logger.info("Placing order: %s", params)

    response = client.place_order(**params)

    logger.info("Order response: %s", response)
    return response
