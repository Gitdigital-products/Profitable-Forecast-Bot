from src.mining_profitability import expected_coins_per_day, usd_profit_per_day

def test_expected_coins_simple():
    # synthetic simple inputs
    hashrate = 1e12  # 1 TH/s
    block_reward = 6.25
    difficulty = 1e13
    coins = expected_coins_per_day(hashrate, block_reward, difficulty)
    assert coins > 0

def test_usd_profit_simple():
    coins = 0.001
    price = 30000
    power_w = 3000
    elec = 0.12
    profit = usd_profit_per_day(coins, price, power_w, elec)
    # revenue = 0.001*30000 = 30; cost = 3kW * 24 * 0.12 = 8.64 -> profit ~ 21.36
    assert 20 < profit < 25