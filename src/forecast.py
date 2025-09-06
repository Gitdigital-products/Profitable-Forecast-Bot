"""
Simple CLI to fetch price history, fit Prophet, forecast price, then compute projected daily profit.
"""
import argparse
import yaml
import pandas as pd
from prophet import Prophet
from src.data_fetcher import get_price_history, get_current_price
from src.mining_profitability import expected_coins_per_day, usd_profit_per_day

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def prepare_prophet_df(price_df: pd.DataFrame):
    df = price_df.rename(columns={"timestamp": "ds", "price": "y"})[["ds", "y"]]
    # Prophet expects ds (datetime) and y (numeric)
    return df

def run_forecast(config, days=7):
    coin_id = config.get("coin_id", "bitcoin")
    vs_currency = config.get("vs_currency", "usd")
    history_days = config.get("history_days", 180)

    print(f"Fetching {history_days} days of {coin_id} price history...")
    price_df = get_price_history(coin_id, vs_currency=vs_currency, days=history_days)
    df = prepare_prophet_df(price_df)

    m = Prophet()
    m.fit(df)

    future = m.make_future_dataframe(periods=days)
    forecast = m.predict(future)

    # use last forecasted price (median yhat) for day-by-day projection
    forecasted = forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(days)

    # Mining params
    hashrate = float(config.get("hashrate_hs", 0))
    power_watts = float(config.get("power_watts", 0))
    electricity = float(config.get("electricity_usd_per_kwh", 0.12))
    block_reward = float(config.get("block_reward", 0))
    difficulty = config.get("difficulty", None)

    # If difficulty not provided, user should supply it; otherwise we can't compute expected coins reliably.
    if difficulty is None:
        raise RuntimeError("difficulty not provided in config. Add 'difficulty' or extend data_fetcher to pull it.")

    results = []
    for _, row in forecasted.iterrows():
        price = float(row["yhat"])
        coins_day = expected_coins_per_day(hashrate, block_reward, float(difficulty))
        profit = usd_profit_per_day(coins_day, price, power_watts, electricity)
        results.append({
            "date": row["ds"].strftime("%Y-%m-%d"),
            "price_usd": price,
            "expected_coins_day": coins_day,
            "expected_profit_usd": profit
        })
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--days", type=int, default=7)
    args = parser.parse_args()

    config = load_config(args.config)
    out = run_forecast(config, days=args.days)
    import json
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()