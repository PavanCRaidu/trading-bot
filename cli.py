import click
import os
from dotenv import load_dotenv
from bot.client import BinanceTestnetClient
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger

# Load environment variables from .env file
load_dotenv()

@click.group()
def cli():
    """Binance Futures Testnet Trading Bot CLI."""
    pass

@cli.command()
@click.option('--symbol', required=True, callback=validate_symbol, help='Trading symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, callback=validate_side, help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', required=True, callback=validate_order_type, help='Order type (MARKET, LIMIT, STOP_MARKET)')
@click.option('--quantity', required=True, callback=validate_quantity, help='Quantity to trade')
@click.option('--price', callback=validate_price, help='Price for LIMIT or STOP_MARKET orders', default=None)
def trade(symbol, side, order_type, quantity, price):
    """Place a new order on the Binance Futures Testnet."""
    
    if order_type in ['LIMIT', 'STOP_MARKET'] and price is None:
        click.secho(f"Error: Price must be provided for {order_type} orders.", fg='red')
        return

    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        click.secho("Error: API credentials not found. Please check your .env file.", fg='red')
        return

    click.echo(f"Initializing connection to Binance Futures Testnet...")
    
    try:
        # Initialize Client
        client = BinanceTestnetClient(api_key, api_secret)
        manager = OrderManager(client)
        
        click.echo(f"Placing {order_type} {side} order for {quantity} {symbol}...")
        
        # Place order
        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        click.secho("\n--- Order Success ---", fg='green', bold=True)
        click.echo(f"Order ID: {response.get('orderId')}")
        click.echo(f"Status: {response.get('status')}")
        click.echo(f"Executed Qty: {response.get('executedQty')}")
        if response.get('avgPrice') and float(response.get('avgPrice')) > 0:
            click.echo(f"Average Price: {response.get('avgPrice')}")
            
    except Exception as e:
        click.secho(f"\n--- Order Failed ---", fg='red', bold=True)
        click.echo(str(e))
        click.echo("Check the logs for more details.")

if __name__ == '__main__':
    cli()
