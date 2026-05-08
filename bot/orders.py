from .client import BinanceTestnetClient
from .logging_config import logger
from binance.exceptions import BinanceAPIException

class OrderManager:
    def __init__(self, client: BinanceTestnetClient):
        self.client = client.client

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
        """
        Places an order on Binance Futures Testnet.
        """
        logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol} at price {price}")
        
        try:
            params = {
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'quantity': quantity,
            }
            
            if order_type == 'LIMIT':
                if price is None:
                    raise ValueError("Price must be specified for LIMIT orders.")
                params['timeInForce'] = 'GTC'
                params['price'] = price
                
            elif order_type == 'STOP_MARKET':
                if stop_price is None:
                    if price is None:
                        raise ValueError("Stop price must be specified for STOP_MARKET orders.")
                    stop_price = price
                params['stopPrice'] = stop_price
                params['closePosition'] = 'false'
            
            logger.info(f"Order request params: {params}")
            response = self.client.futures_create_order(**params)
            
            # Log success
            logger.info(f"Order placed successfully. Order ID: {response.get('orderId')}")
            logger.info(f"Response details: {response}")
            return response

        except BinanceAPIException as e:
            logger.error(f"Failed to place order due to API error: {e.status_code} - {e.message}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing order: {e}")
            raise
