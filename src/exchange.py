"""Exchange Integration"""

import ccxt.async_support as ccxt
from typing import Dict, Any, Optional
from loguru import logger
from dataclasses import dataclass
import pandas as pd


@dataclass
class MarketData:
    """Market data container"""
    symbol: str
    current_price: float
    portfolio_value: float
    ohlcv: pd.DataFrame
    
    def to_dataframe(self) -> pd.DataFrame:
        return self.ohlcv


class ExchangeClient:
    """Exchange integration using CCXT"""
    
    def __init__(self, config: dict, mode: str = "paper"):
        self.config = config
        self.mode = mode
        self.exchange = None
        
        logger.info(f"ExchangeClient initialized in {mode} mode")
    
    async def _get_exchange(self):
        """Initialize exchange connection"""
        if self.exchange is None:
            if self.mode == "paper":
                self.exchange = ccxt.binance({
                    'sandbox': True,
                    'enableRateLimit': True,
                })
            else:
                self.exchange = ccxt.binance({
                    'apiKey': self.config.get('binance_api_key'),
                    'secret': self.config.get('binance_secret_key'),
                    'enableRateLimit': True,
                })
        
        return self.exchange
    
    async def get_market_data(self, symbol: str) -> MarketData:
        """Fetch market data from exchange"""
        exchange = await self._get_exchange()
        
        ticker = await exchange.fetch_ticker(symbol)
        ohlcv = await exchange.fetch_ohlcv(symbol, timeframe='1h', limit=100)
        
        df = pd.DataFrame(
            ohlcv,
            columns=['timestamp', 'open', 'high', 'low', 'close', 'volume']
        )
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
        
        portfolio_value = await self._get_portfolio_value()
        
        return MarketData(
            symbol=symbol,
            current_price=ticker['last'],
            portfolio_value=portfolio_value,
            ohlcv=df
        )
    
    async def place_order(
        self,
        symbol: str,
        side: str,
        amount: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        """Place an order on the exchange"""
        exchange = await self._get_exchange()
        
        if self.mode == "paper":
            logger.info(f"[PAPER] {side.upper()} {amount} {symbol} @ {price}")
            return {
                'id': 'paper_order',
                'symbol': symbol,
                'side': side,
                'amount': amount,
                'price': price,
                'status': 'filled'
            }
        
        order = await exchange.create_order(
            symbol=symbol,
            type='market',
            side=side,
            amount=amount
        )
        
        logger.info(f"Order placed: {order['id']}")
        return order
    
    async def _get_portfolio_value(self) -> float:
        """Get current portfolio value"""
        if self.mode == "paper":
            return 10000.0
        
        exchange = await self._get_exchange()
        balance = await exchange.fetch_balance()
        return float(balance.get('total', {}).get('USDT', 0))
    
    async def close(self):
        """Close exchange connection"""
        if self.exchange:
            await self.exchange.close()
            logger.info("Exchange connection closed")
