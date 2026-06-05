=== FILE: generate_repo.py ===
import os

FILES = {
    "README.md": "# gold-signal-engine\n\nGenerated automatically.",
    "requirements.txt": "MetaTrader5\npandas\nnumpy\nPyYAML\nrequests\npytz\npython-telegram-bot==13.15\nscikit-learn",
    "config.yaml": "telegram:\n  bot_token: \"YOUR_TELEGRAM_BOT_TOKEN_HERE\"\n  chat_id: \"YOUR_TELEGRAM_CHAT_ID_HERE\"\n\nmt5:\n  symbol: \"XAUUSD\"\n  timeframe: \"M1\"\n  bars: 500\n\noanda:\n  api_key: \"YOUR_OANDA_API_KEY_HERE\"\n  account_id: \"YOUR_OANDA_ACCOUNT_ID_HERE\"\n\nmacro:\n  dxy_url: \"https://api.example.com/dxy\"\n  us10y_url: \"https://api.example.com/us10y\"\n\nengine:\n  loop_interval_seconds: 60\n  min_confidence: 60\n  enable_telegram: true\n  enable_logging: true",
    "main.py": "print('Main bot file placeholder. Full logic will be added next.')",
    "data/mt5_client.py": "print('MT5 client placeholder')",
    "data/oanda_client.py": "print('OANDA client placeholder')",
    "data/macro_client.py": "print('Macro client placeholder')",
    "engines/structure_engine.py": "print('Structure engine placeholder')",
    "engines/liquidity_engine.py": "print('Liquidity engine placeholder')",
    "engines/volatility_engine.py": "print('Volatility engine placeholder')",
    "engines/macro_engine.py": "print('Macro engine placeholder')",
    "engines/confluence_engine.py": "print('Confluence engine placeholder')",
    "signals/signal_engine.py": "print('Signal engine placeholder')",
    "signals/telegram_client.py": "print('Telegram client placeholder')",
}

def ensure_dirs():
    for path in FILES.keys():
        folder = os.path.dirname(path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder)

def write_files():
    for path, content in FILES.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

if __name__ == "__main__":
    ensure_dirs()
    write_files()
    print("gold-signal-engine project created successfully.")
