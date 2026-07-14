"""Technical Indicators"""

import pandas as pd
import pandas_ta as ta
from typing import Dict, Any
from loguru import logger
from dataclasses import dataclass


@dataclass
class Signal:
    """Trading signal"""
    action: str  # "buy", "sell", or "hold"
    confidence: float  # 0 to 1
    reason: str


class TechnicalIndicators:
    """Calculate technical indicators and generate signals"""
    
    def __init__(self, config: dict):
        self.config = config
        self.indicators_config = config.get("indicators", {})
        
        logger.info("TechnicalIndicators initialized")
    
    def generate_signal(self, market_data: Dict[str, Any]) -> Signal:
        """Generate trading signal based on technical indicators"""
        df = market_data.to_dataframe() if hasattr(market_data, 'to_dataframe') else market_data
        
        if len(df) < 50:
            logger.warning("Insufficient data for technical analysis")
            return Signal(action="hold", confidence=0.0, reason="Insufficient data")
        
        rsi_signal = self._analyze_rsi(df)
        macd_signal = self._analyze_macd(df)
        bb_signal = self._analyze_bollinger_bands(df)
        
        signals = [rsi_signal, macd_signal, bb_signal]
        buy_count = sum(1 for s in signals if s == "buy")
        sell_count = sum(1 for s in signals if s == "sell")
        
        if buy_count >= 2:
            confidence = buy_count / len(signals)
            return Signal(action="buy", confidence=confidence, reason=f"Technical: {buy_count}/3 bullish")
        elif sell_count >= 2:
            confidence = sell_count / len(signals)
            return Signal(action="sell", confidence=confidence, reason=f"Technical: {sell_count}/3 bearish")
        else:
            return Signal(action="hold", confidence=0.0, reason="Technical: Mixed signals")
    
    def _analyze_rsi(self, df: pd.DataFrame) -> str:
        """Analyze RSI indicator"""
        rsi_period = self.indicators_config.get("rsi", {}).get("period", 14)
        overbought = self.indicators_config.get("rsi", {}).get("overbought", 70)
        oversold = self.indicators_config.get("rsi", {}).get("oversold", 30)
        
        rsi = ta.rsi(df["close"], length=rsi_period)
        current_rsi = rsi.iloc[-1]
        
        if current_rsi < oversold:
            return "buy"
        elif current_rsi > overbought:
            return "sell"
        return "neutral"
    
    def _analyze_macd(self, df: pd.DataFrame) -> str:
        """Analyze MACD indicator"""
        macd_config = self.indicators_config.get("macd", {})
        fast = macd_config.get("fast", 12)
        slow = macd_config.get("slow", 26)
        signal = macd_config.get("signal", 9)
        
        macd = ta.macd(df["close"], fast=fast, slow=slow, signal=signal)
        macd_line = macd.iloc[:, 0]
        signal_line = macd.iloc[:, 1]
        
        if macd_line.iloc[-1] > signal_line.iloc[-1] and macd_line.iloc[-2] <= signal_line.iloc[-2]:
            return "buy"
        elif macd_line.iloc[-1] < signal_line.iloc[-1] and macd_line.iloc[-2] >= signal_line.iloc[-2]:
            return "sell"
        return "neutral"
    
    def _analyze_bollinger_bands(self, df: pd.DataFrame) -> str:
        """Analyze Bollinger Bands"""
        bbands = ta.bbands(df["close"], length=20)
        upper = bbands.iloc[:, 0]
        middle = bbands.iloc[:, 1]
        lower = bbands.iloc[:, 2]
        
        current_price = df["close"].iloc[-1]
        
        if current_price < lower.iloc[-1]:
            return "buy"
        elif current_price > upper.iloc[-1]:
            return "sell"
        return "neutral"
