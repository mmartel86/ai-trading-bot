"""AI Trading Agent - Core decision making logic"""

import asyncio
from typing import Optional
from loguru import logger

from src.sentiment import SentimentAnalyzer
from src.indicators import TechnicalIndicators
from src.strategy import TradingStrategy
from src.risk_manager import RiskManager
from src.exchange import ExchangeClient


class TradingAgent:
    """AI-powered trading agent that combines technical and sentiment analysis"""
    
    def __init__(self, config: dict, mode: str = "paper"):
        self.config = config
        self.mode = mode
        self.running = False
        
        self.sentiment_analyzer = SentimentAnalyzer(config)
        self.indicators = TechnicalIndicators(config)
        self.strategy = TradingStrategy(config)
        self.risk_manager = RiskManager(config)
        self.exchange = ExchangeClient(config, mode)
        
        logger.info(f"TradingAgent initialized in {mode} mode")
    
    async def run(self, symbol: str):
        """Main trading loop"""
        self.running = True
        logger.info(f"Starting trading loop for {symbol}")
        
        while self.running:
            try:
                await self._trading_cycle(symbol)
                await asyncio.sleep(self.config.get("interval", 60))
            except Exception as e:
                logger.error(f"Error in trading cycle: {e}")
                await asyncio.sleep(10)
    
    async def _trading_cycle(self, symbol: str):
        """Execute one trading cycle"""
        logger.debug(f"Executing trading cycle for {symbol}")
        
        market_data = await self.exchange.get_market_data(symbol)
        sentiment_score = await self.sentiment_analyzer.analyze(symbol)
        
        technical_signal = self.indicators.generate_signal(market_data)
        final_signal = self.strategy.combine_signals(
            technical_signal,
            sentiment_score
        )
        
        if final_signal.action != "hold":
            position_size = self.risk_manager.calculate_position_size(
                symbol,
                final_signal.confidence,
                market_data
            )
            
            order = await self.exchange.place_order(
                symbol=symbol,
                side=final_signal.action,
                amount=position_size,
                price=market_data.current_price
            )
            
            logger.info(f"Order placed: {final_signal.action} {position_size} {symbol}")
    
    async def stop(self):
        """Stop the trading agent"""
        self.running = False
        await self.exchange.close()
        logger.info("Trading agent stopped")
