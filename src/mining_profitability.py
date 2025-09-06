"""
Mining profitability math.

Standard approximation for expected coins per day:
    expected_coins_per_day = (86400 * H * block_reward) / (2**32 * difficulty)

Where:
- H = miner hashrate in hashes/sec
- difficulty = network difficulty
- block_reward = coin reward per block (including fees approximation)
Reference: common mining calculator derivations (bitcoin.stackexchange).
"""
from typing import Optional

SECONDS_PER_DAY = 86400
DIFFICULTY_FACTOR = 2 ** 32

def expected_coins_per_day(hashrate_hs: float, block_reward: float, difficulty: float) -> float:
    if difficulty <= 0:
        raise ValueError("difficulty must be > 0")
    return (SECONDS_PER_DAY * hashrate_hs * block_reward) / (DIFFICULTY_FACTOR * difficulty)

def usd_profit_per_day(expected_coins: float, coin_price_usd: float, power_watts: float, electricity_usd_per_kwh: float) -> float:
    revenue = expected_coins * coin_price_usd
    power_kw = power_watts / 1000.0
    energy_cost_per_day = power_kw * 24.0 * electricity_usd_per_kwh
    return revenue - energy_cost_per_day