=====================

main.py

=====================

from data.loader import fetch_historical from data.preprocess import clean_data, normalize from models.train import train_model from models.predict import forecast from models.evaluate import evaluate from strategy.logic import trading_signal from strategy.risk import position_size from execution.paper_trader import PaperTrader

def run_bot(symbol="AAPL", capital=10000): print(f"Running Profitable Forecast Bot for {symbol}...")

# 1. Load & preprocess data
df = fetch_historical(symbol)
df = clean_data(df)
df_norm = normalize(df)

# 2. Train model
model = train_model(df_norm)

# 3. Forecast
predictions = forecast(days_ahead=7, start_idx=len(df_norm))
print("Predictions:", predictions)

# 4. Strategy signals
signals = trading_signal(predictions)
print("Signals:", signals)

# 5. Paper trading
trader = PaperTrader(initial_capital=capital)
last_close = df["Close"].iloc[-1]
for signal, price in zip(signals, predictions[1:]):
    if signal == "BUY":
        shares = position_size(capital, risk_per_trade=0.01, stop_loss=price*0.98, entry=price)
        trader.buy(price, shares)
    elif signal == "SELL":
        trader.sell(price)

# 6. Performance summary
report = trader.summary()
print("Paper Trading Report:", report)

if name == "main": run_bot()

=====================

execution/paper_trader.py

=====================

class PaperTrader: def init(self, initial_capital=10000): self.capital = initial_capital self.positions = 0 self.trade_log = []

def buy(self, price, shares):
    cost = price * shares
    if cost <= self.capital:
        self.capital -= cost
        self.positions += shares
        self.trade_log.append({"action": "BUY", "price": price, "shares": shares})

def sell(self, price):
    if self.positions > 0:
        revenue = price * self.positions
        self.capital += revenue
        self.trade_log.append({"action": "SELL", "price": price, "shares": self.positions})
        self.positions = 0

def summary(self):
    return {
        "Final Capital": round(self.capital, 2),
        "Open Positions": self.positions,
        "Trades": self.trade_log
    }

=====================

execution/paper_trader.py

=====================

from typing import List, Dict, Optional

class Trade: def init(self, side: str, price: float, shares: int, timestamp: str): self.side = side  # 'BUY' or 'SELL' self.price = price self.shares = shares self.timestamp = timestamp

def to_dict(self):
    return {
        'side': self.side,
        'price': self.price,
        'shares': self.shares,
        'timestamp': self.timestamp
    }

class PaperTrader: """ Very simple paper trader that supports a single open position at a time.

Rules:
- On BUY signal: calculate share count using provided position sizing function and open a position.
- On SELL signal: if a position exists, close it fully at the reported price.
- Uses FIFO pricing (no partial fills, no slippage model) — keep it simple for now.
"""
def __init__(self, capital: float = 10000.0):
    self.starting_capital = capital
    self.capital = capital
    self.position = 0  # shares
    self.avg_entry_price: Optional[float] = None
    self.trade_log: List[Dict] = []

def buy(self, price: float, shares: int, timestamp: str):
    cost = price * shares
    if cost > self.capital or shares <= 0:
        return False
    self.capital -= cost
    # if already had a position, compute new weighted avg
    if self.position == 0:
        self.avg_entry_price = price
    else:
        self.avg_entry_price = ((self.avg_entry_price * self.position) + (price * shares)) / (self.position + shares)
    self.position += shares
    t = Trade('BUY', price, shares, timestamp)
    self.trade_log.append(t.to_dict())
    return True

def sell(self, price: float, shares: int, timestamp: str):
    if shares <= 0 or shares > self.position:
        return False
    proceeds = price * shares
    self.capital += proceeds
    self.position -= shares
    if self.position == 0:
        self.avg_entry_price = None
    t = Trade('SELL', price, shares, timestamp)
    self.trade_log.append(t.to_dict())
    return True

def value(self, market_price: float) -> float:
    return self.capital + self.position * market_price

def pnl(self) -> float:
    return self.value(self.avg_entry_price if self.avg_entry_price is not None else 0) - self.starting_capital

def simulate(self, dates: List[str], price_series: List[float], signals: List[str], risk_per_trade: float = 0.01):
    """
    Simulate over a series of forecast prices and signals.

    dates: list of ISO date strings for each forecast day
    price_series: list of forecasted prices (aligned with dates)
    signals: list of signals (e.g., ['BUY','SELL',...]) - length should match price_series
    risk_per_trade: fraction of capital to risk per trade when sizing position

    Returns a dict with final capital, trade log and a daily equity curve (simple points)
    """
    from strategy.risk import position_size

    equity_curve = []

    for ts, price, sig in zip(dates, price_series, signals):
        # simple stop loss guess: 2% below entry
        if sig.upper() == 'BUY':
            stop_loss = price * 0.98
            shares = position_size(self.capital, risk_per_trade, stop_loss, price)
            if shares > 0:
                self.buy(price, shares, ts)
        elif sig.upper() == 'SELL':
            # if we have any position, sell it all
            if self.position > 0:
                self.sell(price, self.position, ts)
        equity_curve.append({'date': ts, 'equity': self.value(price)})

    return {
        'final_capital': self.capital,
        'position': self.position,
        'equity_curve': equity_curve,
        'trade_log': self.trade_log,
        'pnl': self.capital + self.position * (price_series[-1] if len(price_series) else 0) - self.starting_capital
    }

=====================

main.py

=====================

import os import json from datetime import datetime

from data.loader import fetch_historical from data.preprocess import clean_data, normalize from models.train import train_model from models.predict import forecast as model_forecast from models.evaluate import evaluate from strategy.logic import trading_signal from execution.paper_trader import PaperTrader

def run_pipeline(symbol: str = 'BTC-USD', days_history: int = 365, forecast_horizon: int = 7, capital: float = 10000.0): # 1. Load data print(f"Fetching last {days_history} days for {symbol}...") df = fetch_historical(symbol, days=days_history) if df is None or df.empty: raise RuntimeError('No data fetched')

# 2. Preprocess
df_clean = clean_data(df)
df_norm = normalize(df_clean)

# 3. Train (simple linear model on index -> Close)
os.makedirs('models', exist_ok=True)
model = train_model(df_clean, save_path='models/forecast_model.pkl')

# 4. Forecast
start_idx = len(df_clean)  # naive index; model treats X as integer index
preds = model_forecast(days_ahead=forecast_horizon, model_path='models/forecast_model.pkl', start_idx=start_idx)
preds = list(map(float, preds))

# 5. Signals
signals = trading_signal(preds)
# align signals length to preds (signals is len(preds)-1); for simplicity append last action as SELL
if len(signals) < len(preds):
    signals.append('SELL')

# 6. Paper trade
dates = [(datetime.today()).date().isoformat() for _ in range(len(preds))]
trader = PaperTrader(capital=capital)
result = trader.simulate(dates, preds, signals)

# 7. Evaluate (mock using last part of history)
eval_metrics = {'MAE': None, 'RMSE': None}
try:
    # Use last forecast_horizon actuals if available
    y_true = df_clean['Close'].values[-forecast_horizon:]
    if len(y_true) == forecast_horizon:
        eval_metrics = evaluate(y_true, preds)
except Exception:
    pass

out = {
    'symbol': symbol,
    'forecast_horizon': forecast_horizon,
    'predictions': preds,
    'signals': signals,
    'trade_result': result,
    'evaluation': eval_metrics
}

print(json.dumps(out, indent=2))
return out

if name == 'main': run_pipeline()

