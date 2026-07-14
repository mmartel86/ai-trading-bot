"""Trading Strategy - Combine technical and sentiment signals"""

from dataclasses import dataclass
from loguru import logger

from src.indicators import Signal


class TradingStrategy:
    """Combine technical and sentiment signals into final trading decision"""
    
    def __init__(self, config: dict):
        self.config = config
        self.technical_weight = config.get("technical_weight", 0.7)
        self.sentiment_weight = config.get("sentiment_weight", 0.3)
        
        logger.info(f"TradingStrategy initialized (tech: {self.technical_weight}, sentiment: {self.sentiment_weight})")
    
    def combine_signals(self, technical_signal: Signal, sentiment_score: float) -> Signal:
        """
        Combine technical signal with sentiment score
        
        Args:
            technical_signal: Signal from technical analysis
            sentiment_score: Float between -1 (bearish) and 1 (bullish)
        
        Returns:
            Combined trading signal
        """
        tech_score = self._signal_to_score(technical_signal)
        
        combined_score = (
            tech_score * self.technical_weight +
            sentiment_score * self.sentiment_weight
        )
        
        combined_confidence = abs(combined_score)
        
        if combined_score > 0.3:
            action = "buy"
            reason = f"Combined: tech={tech_score:.2f}, sentiment={sentiment_score:.2f}"
        elif combined_score < -0.3:
            action = "sell"
            reason = f"Combined: tech={tech_score:.2f}, sentiment={sentiment_score:.2f}"
        else:
            action = "hold"
            reason = f"Combined: tech={tech_score:.2f}, sentiment={sentiment_score:.2f} (weak signal)"
            combined_confidence = 0.0
        
        logger.info(f"Signal decision: {action} (confidence: {combined_confidence:.2f}) - {reason}")
        
        return Signal(
            action=action,
            confidence=combined_confidence,
            reason=reason
        )
    
    def _signal_to_score(self, signal: Signal) -> float:
        """Convert signal to numerical score"""
        if signal.action == "buy":
            return signal.confidence
        elif signal.action == "sell":
            return -signal.confidence
        return 0.0
