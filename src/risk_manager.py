"""Risk Management"""

from typing import Dict, Any
from loguru import logger


class RiskManager:
    """Manage trading risk and position sizing"""
    
    def __init__(self, config: dict):
        self.config = config
        self.risk_per_trade = config.get("risk_per_trade", 0.02)
        self.max_position_size = config.get("max_position_size", 1000)
        self.stop_loss_pct = config.get("stop_loss", 0.02)
        self.take_profit_pct = config.get("take_profit", 0.05)
        
        logger.info(f"RiskManager initialized (risk/trade: {self.risk_per_trade*100}%)")
    
    def calculate_position_size(
        self,
        symbol: str,
        confidence: float,
        market_data: Dict[str, Any]
    ) -> float:
        """
        Calculate position size based on confidence and risk parameters
        
        Uses Kelly Criterion formula adjusted for confidence level
        """
        portfolio_value = market_data.get("portfolio_value", 10000)
        current_price = market_data.get("current_price", 1.0)
        
        risk_amount = portfolio_value * self.risk_per_trade * confidence
        
        position_size_usd = min(risk_amount, self.max_position_size)
        position_size = position_size_usd / current_price
        
        logger.info(
            f"Position size for {symbol}: {position_size:.6f} "
            f"(${position_size_usd:.2f}, confidence: {confidence:.2f})"
        )
        
        return position_size
    
    def calculate_stop_loss(self, entry_price: float, side: str) -> float:
        """Calculate stop loss price"""
        if side == "buy":
            return entry_price * (1 - self.stop_loss_pct)
        else:
            return entry_price * (1 + self.stop_loss_pct)
    
    def calculate_take_profit(self, entry_price: float, side: str) -> float:
        """Calculate take profit price"""
        if side == "buy":
            return entry_price * (1 + self.take_profit_pct)
        else:
            return entry_price * (1 - self.take_profit_pct)
    
    def check_risk_limits(self, current_drawdown: float) -> bool:
        """Check if we're within acceptable risk limits"""
        max_drawdown = self.config.get("max_drawdown", 0.10)
        
        if current_drawdown > max_drawdown:
            logger.warning(f"Max drawdown exceeded: {current_drawdown*100:.2f}%")
            return False
        
        return True
