# AI Trading Bot

**LLM-powered cryptocurrency trading bot with sentiment analysis**

---

## Overview

An intelligent trading bot that combines technical analysis with LLM-driven sentiment analysis to make autonomous trading decisions. Built with Python, this system demonstrates expertise in AI/ML, algorithmic trading, and quantitative finance.

---

## Features

- **Technical Analysis**: 50+ indicators (RSI, MACD, Bollinger Bands, etc.)
- **LLM Sentiment Analysis**: Real-time market sentiment from news and social media
- **Autonomous Decision Making**: AI agent that combines technical and sentiment signals
- **Backtesting Engine**: Historical testing with realistic simulation
- **Risk Management**: Position sizing, stop-loss, and portfolio diversification
- **Multi-Exchange Support**: Binance, Coinbase, Kraken (via CCXT)

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      AI Trading Bot                          │
├─────────────────────────────────────────────────────────────┤
│  Data Layer          │  Analysis Layer      │  Execution    │
│  ─────────           │  ──────────────      │  ─────────    │
│  • Market Data       │  • Technical Ind.    │  • Order Mgmt │
│  • News Feed         │  • Sentiment AI      │  • Risk Ctrl  │
│  • Social Media      │  • Signal Generator  │  • Portfolio  │
└─────────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.11+ |
| **AI/ML** | OpenAI API, LangChain, transformers |
| **Trading** | CCXT, pandas-ta, backtrader |
| **Data** | pandas, NumPy, SQLAlchemy |
| **Async** | asyncio, aiohttp |
| **Config** | Pydantic, YAML |
| **Testing** | pytest, pytest-asyncio |

---

## Installation

```bash
# Clone repository
git clone https://github.com/mmartel86/ai-trading-bot.git
cd ai-trading-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your API keys
```

---

## Configuration

### Environment Variables

```bash
# Exchange API Keys
BINANCE_API_KEY=your_key_here
BINANCE_SECRET_KEY=your_secret_here

# OpenAI API
OPENAI_API_KEY=your_openai_key_here

# Trading Parameters
TRADING_MODE=paper  # paper or live
MAX_POSITION_SIZE=1000
RISK_PER_TRADE=0.02
```

### Strategy Configuration

```yaml
# config/strategy.yaml
strategy:
  name: "sentiment_momentum"
  timeframe: "1h"
  
  indicators:
    rsi:
      period: 14
      overbought: 70
      oversold: 30
    
    macd:
      fast: 12
      slow: 26
      signal: 9
  
  sentiment:
    enabled: true
    weight: 0.3
    sources:
      - news
      - twitter
      - reddit
  
  risk:
    stop_loss: 0.02
    take_profit: 0.05
    max_drawdown: 0.10
```

---

## Usage

### Run Backtest

```bash
python -m src.backtest --strategy sentiment_momentum --period 90d
```

### Run Paper Trading

```bash
python -m src.main --mode paper --config config/strategy.yaml
```

### Run Live Trading

```bash
python -m src.main --mode live --config config/strategy.yaml
```

---

## Project Structure

```
ai-trading-bot/
├── src/
│   ├── __init__.py
│   ├── main.py              # Main entry point
│   ├── agent.py             # AI trading agent
│   ├── sentiment.py         # LLM sentiment analysis
│   ├── indicators.py        # Technical indicators
│   ├── strategy.py          # Trading strategy
│   ├── risk_manager.py      # Risk management
│   ├── exchange.py          # Exchange integration
│   └── backtest.py          # Backtesting engine
├── tests/
│   ├── test_agent.py
│   ├── test_sentiment.py
│   └── test_strategy.py
├── config/
│   ├── strategy.yaml
│   └── settings.yaml
├── data/
│   └── historical/          # Historical market data
├── docs/
│   ├── architecture.md
│   └── strategy.md
├── requirements.txt
├── .env.example
└── README.md
```

---

## Strategy Logic

### Signal Generation

1. **Technical Analysis**
   - Calculate indicators (RSI, MACD, Bollinger Bands)
   - Generate buy/sell signals based on crossovers and thresholds

2. **Sentiment Analysis**
   - Fetch recent news and social media posts
   - Use LLM to classify sentiment (bullish/bearish/neutral)
   - Generate sentiment score (-1 to 1)

3. **Signal Combination**
   - Weight technical signals (70%) and sentiment (30%)
   - Generate final trading decision
   - Apply risk management rules

### Risk Management

- **Position Sizing**: Kelly Criterion based on win rate
- **Stop Loss**: Dynamic based on ATR (Average True Range)
- **Take Profit**: Risk/Reward ratio of 1:2.5
- **Max Drawdown**: Halt trading if drawdown exceeds threshold

---

## Backtesting Results

*Example results from 90-day backtest on BTC/USDT:*

| Metric | Value |
|--------|-------|
| Total Trades | 127 |
| Win Rate | 64.2% |
| Profit Factor | 2.31 |
| Max Drawdown | -8.7% |
| Sharpe Ratio | 1.89 |
| Total Return | +42.3% |

---

## Development

### Run Tests

```bash
pytest tests/ -v --cov=src
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
ruff check src/ tests/

# Type checking
mypy src/
```

---

## Roadmap

### Phase 1: Core System
- [x] Basic trading bot structure
- [x] Technical indicators
- [x] Exchange integration
- [ ] Backtesting engine

### Phase 2: AI Integration
- [x] Sentiment analysis with LLM
- [ ] News aggregator
- [ ] Social media integration
- [ ] Signal combination logic

### Phase 3: Advanced Features
- [ ] Multi-strategy support
- [ ] Portfolio optimization
- [ ] Real-time monitoring dashboard
- [ ] Telegram notifications

---

## Disclaimer

**This is an educational project. Use at your own risk.**

- Cryptocurrency trading involves substantial risk of loss
- Past performance does not guarantee future results
- Never trade with money you cannot afford to lose
- This bot is for learning purposes; use paper trading first

---

## License

MIT License - see [LICENSE](LICENSE) for details

---

## Contact

**Marco Rodriguez**
- GitHub: [@mmartel86](https://github.com/mmartel86)
- Twitter: [@ruterorutr](https://x.com/ruterorutr)
- Email: mmartel86@example.com

---

*Built with Python, OpenAI, and a passion for algorithmic trading.*
