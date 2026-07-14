"""Configuration loader"""

import yaml
from pathlib import Path
from typing import Dict, Any
from dotenv import load_dotenv
import os


def load_config(config_path: str) -> Dict[str, Any]:
    """Load configuration from YAML file and environment variables"""
    load_dotenv()
    
    config_file = Path(config_path)
    if config_file.exists():
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
    else:
        config = {}
    
    config['binance_api_key'] = os.getenv('BINANCE_API_KEY')
    config['binance_secret_key'] = os.getenv('BINANCE_SECRET_KEY')
    config['openai_api_key'] = os.getenv('OPENAI_API_KEY')
    
    config['risk_per_trade'] = float(os.getenv('RISK_PER_TRADE', '0.02'))
    config['max_position_size'] = float(os.getenv('MAX_POSITION_SIZE', '1000'))
    
    return config
