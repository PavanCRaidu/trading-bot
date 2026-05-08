from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

class BinanceTestnetClient:
    def __init__(self, api_key: str, api_secret: str):
        if not api_key or not api_secret:
            logger.error("API Key or Secret is missing.")
            raise ValueError("API Key and Secret must be provided.")
        
        try:
            # Initialize Binance client
            # Setting testnet=True handles the REST endpoints correctly for spot
            # For futures, python-binance has a distinct set of methods
            self.client = Client(api_key, api_secret, testnet=True)
            
            # Explicitly pointing to the futures testnet URL
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
            
            # Verify connection
            self.client.futures_ping()
            logger.info("Successfully connected to Binance Futures Testnet.")
        except BinanceAPIException as e:
            logger.error(f"Binance API Exception during initialization: {e}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Binance Request Exception during initialization: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during initialization: {e}")
            raise
