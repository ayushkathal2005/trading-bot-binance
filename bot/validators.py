def validate_inputs(side, order_type, quantity, price=None):
    """Check that the user provided valid order parameters."""

    if side not in ("BUY", "SELL"):
        raise ValueError(f"Side must be BUY or SELL, got '{side}'")

    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError(f"Order type must be MARKET or LIMIT, got '{order_type}'")

    if quantity <= 0:
        raise ValueError("Quantity has to be greater than zero")

    if order_type == "LIMIT" and price is None:
        raise ValueError("You need to provide a price for LIMIT orders")

    if price is not None and price <= 0:
        raise ValueError("Price must be a positive number")
