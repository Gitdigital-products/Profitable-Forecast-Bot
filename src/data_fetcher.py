import time
import requests
import pandas as pd

COINGECKO_BASE = "https://api.coingecko.com/api/v3"

def get_price_history(coin_id: str, vs_currency: str = "usd", days: int = 90):
    """
    Returns pandas DataFrame with columns ['timestamp','price'] for the last `days`.
    Uses CoinGecko's /coins/{id}/market_chart endpoint.
    """
    url = f"{COINGECKO_BASE}/coins/{coin_id}/market_chart"
    params = {"vs_currency": vs_currency, "days": days}
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    prices = data.get("prices", [])
    df = pd.DataFrame(prices, columns=["timestamp", "price"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df

def get_current_price(coin_id: str, vs_currency: str = "usd"):
    url = f"{COINGECKO_BASE}/simple/price"
    params = {"ids": coin_id, "vs_currencies": vs_currency}
    r = requests.get(url, params=params, timeout=8)
    r.raise_for_status()
    return r.json().get(coin_id, {}).get(vs_currency)

def get_network_difficulty_for_bitcoin():
    """
    Simple fetch for Bitcoin difficulty via CoinGecko 'status_updates' isn't available;
    instead we fetch block explorer APIs or rely on manual input / coin-specific APIs.
    For now, return None (user can supply difficulty in config).
    """
    return None