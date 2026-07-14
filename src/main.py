"""AI Trading Bot - Main Entry Point"""

import asyncio
import argparse
from pathlib import Path
from loguru import logger

from src.agent import TradingAgent
from src.config import load_config


async def main():
    parser = argparse.ArgumentParser(description="AI Trading Bot")
    parser.add_argument(
        "--mode",
        choices=["paper", "live"],
        default="paper",
        help="Trading mode (paper or live)"
    )
    parser.add_argument(
        "--config",
        type=str,
        default="config/strategy.yaml",
        help="Path to strategy configuration file"
    )
    parser.add_argument(
        "--symbol",
        type=str,
        default="BTC/USDT",
        help="Trading pair symbol"
    )
    args = parser.parse_args()

    logger.info(f"Starting AI Trading Bot in {args.mode} mode")
    
    config = load_config(args.config)
    agent = TradingAgent(config=config, mode=args.mode)
    
    try:
        await agent.run(symbol=args.symbol)
    except KeyboardInterrupt:
        logger.info("Shutting down gracefully...")
        await agent.stop()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        await agent.stop()
        raise


if __name__ == "__main__":
    asyncio.run(main())
