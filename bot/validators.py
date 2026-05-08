import click

def validate_symbol(ctx, param, value):
    """Validates the trading symbol (e.g., BTCUSDT)."""
    if not value or len(value) < 5 or not value.isalnum():
        raise click.BadParameter("Symbol must be alphanumeric and at least 5 characters long (e.g., BTCUSDT).")
    return value.upper()

def validate_side(ctx, param, value):
    """Validates the order side."""
    value = value.upper()
    if value not in ["BUY", "SELL"]:
        raise click.BadParameter("Side must be either BUY or SELL.")
    return value

def validate_order_type(ctx, param, value):
    """Validates the order type."""
    value = value.upper()
    if value not in ["MARKET", "LIMIT", "STOP_MARKET"]:
        raise click.BadParameter("Order type must be MARKET, LIMIT, or STOP_MARKET.")
    return value

def validate_quantity(ctx, param, value):
    """Validates the order quantity."""
    try:
        qty = float(value)
        if qty <= 0:
            raise ValueError
        return qty
    except ValueError:
        raise click.BadParameter("Quantity must be a positive number.")

def validate_price(ctx, param, value):
    """Validates the order price (required for limit and stop orders)."""
    if value is None:
        return value
    try:
        price = float(value)
        if price <= 0:
            raise ValueError
        return price
    except ValueError:
        raise click.BadParameter("Price must be a positive number.")
