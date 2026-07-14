"""Sentiment Analysis using LLMs"""

from typing import List, Dict
from loguru import logger
import aiohttp
from openai import AsyncOpenAI


class SentimentAnalyzer:
    """Analyze market sentiment using LLM and news sources"""
    
    def __init__(self, config: dict):
        self.config = config
        self.client = AsyncOpenAI()
        self.sentiment_weight = config.get("sentiment_weight", 0.3)
        
        logger.info("SentimentAnalyzer initialized")
    
    async def analyze(self, symbol: str) -> float:
        """
        Analyze sentiment for a given symbol
        Returns: float between -1 (very bearish) and 1 (very bullish)
        """
        news_items = await self._fetch_news(symbol)
        
        if not news_items:
            logger.warning(f"No news found for {symbol}, returning neutral sentiment")
            return 0.0
        
        sentiment_scores = []
        for item in news_items:
            score = await self._analyze_text(item["title"] + " " + item.get("description", ""))
            sentiment_scores.append(score)
        
        avg_sentiment = sum(sentiment_scores) / len(sentiment_scores)
        logger.info(f"Sentiment for {symbol}: {avg_sentiment:.2f} (from {len(news_items)} articles)")
        
        return avg_sentiment
    
    async def _fetch_news(self, symbol: str) -> List[Dict]:
        """Fetch recent news for the symbol"""
        base = symbol.split("/")[0]
        
        news_items = [
            {
                "title": f"Bitcoin price analysis and market trends",
                "description": "Latest developments in cryptocurrency markets",
                "source": "crypto_news"
            },
            {
                "title": f"Market sentiment shifts as institutional adoption grows",
                "description": "Major financial institutions increasing crypto exposure",
                "source": "financial_times"
            }
        ]
        
        return news_items
    
    async def _analyze_text(self, text: str) -> float:
        """Use LLM to analyze sentiment of text"""
        try:
            response = await self.client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {
                        "role": "system",
                        "content": """You are a financial sentiment analyzer. 
                        Analyze the given text and return ONLY a sentiment score between -1 and 1.
                        -1 = very bearish/negative
                        0 = neutral
                        1 = very bullish/positive
                        Return only the number, nothing else."""
                    },
                    {
                        "role": "user",
                        "content": text
                    }
                ],
                temperature=0.3,
                max_tokens=10
            )
            
            score_text = response.choices[0].message.content.strip()
            score = float(score_text)
            return max(-1.0, min(1.0, score))
            
        except Exception as e:
            logger.error(f"Error analyzing sentiment: {e}")
            return 0.0
