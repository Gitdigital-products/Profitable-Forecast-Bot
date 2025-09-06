import pytest
from src.data_fetcher import get_bitcoin_difficulty, get_bitcoin_block_reward

def test_bitcoin_difficulty_fetch():
    diff = get_bitcoin_difficulty()
    assert diff > 1e12  # modern BTC difficulty is huge

def test_bitcoin_block_reward_fetch():
    reward = get_bitcoin_block_reward()
    # Current BTC block reward should be around 3.125 or 6.25 depending on halving
    assert 0 < reward < 10