# 📈 Profitable-Forecast-Bot

<div align="center">

![License](https://img.shields.io/github/license/Gitdigital-products/Profitable-Forecast-Bot?style=for-the-badge&color=blue)
![Stars](https://img.shields.io/github/stars/Gitdigital-products/Profitable-Forecast-Bot?style=for-the-badge&color=gold)
![Issues](https://img.shields.io/github/issues/Gitdigital-products/Profitable-Forecast-Bot?style=for-the-badge&color=red)
![Repo Size](https://img.shields.io/github/repo-size/Gitdigital-products/Profitable-Forecast-Bot?style=for-the-badge&color=green)

<br />

![Solana](https://img.shields.io/badge/Solana-9945FF?style=for-the-badge&logo=solana&logoColor=white)
![Rust](https://img.shields.io/badge/rust-%23E0212C.svg?style=for-the-badge&logo=rust&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![TensorFlow](https://img.shields.io/badge/TensorFlow-%23FF6F00.svg?style=for-the-badge&logo=TensorFlow&logoColor=white)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)

<br />

[![Build Status](https://img.shields.io/github/actions/workflow/status/Gitdigital-products/Profitable-Forecast-Bot/main.yml?style=for-the-badge&label=Build+Status)](https://github.com/Gitdigital-products/Profitable-Forecast-Bot/actions)
![Uptime](https://img.shields.io/badge/Bot_Uptime-99.9%25-brightgreen?style=for-the-badge)
![Trading Pair](https://img.shields.io/badge/Market-SOL%2FUSDC-informational?style=for-the-badge)

</div>

---

# Profitable-Forecast-Bot / ProfitSight

![ProfitSight CI](https://github.com/RickCreator87//actions/workflows/ci.yml/badge.svg)

ProfitSight is the analytics & backtesting module of the Profitable-Forecast-Bot.  
It provides advanced backtesting, per-trade metrics, forecast overlays, and automated test reports.

---

## Running ProfitSight Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
pip install streamlit plotly pandas pytest

# Profitable-Forecast-Bot

Profitability Forecast Bot – predicts mining returns using market trends and network stats.

## What this repo contains
- `src/data_fetcher.py` - fetches price & network data (CoinGecko).
- `src/mining_profitability.py` - calculates expected coin/day and USD profit.
- `src/forecast.py` - fits a Prophet model to price history and produces short-term forecasts.
- `Dockerfile`, `requirements.txt`, simple CI & tests.

## Quickstart (local)
1. Clone:
   ```bash
   git clone https://github.com/RickCreator87/Profitable-Forecast-Bot.git
   cd Profitable-Forecast-Bot
- Auto-fetch: If `coin_id=bitcoin`, the bot now fetches network difficulty (Blockchain.com API) and block reward (Blockchair API) automatically. No need to hardcode values.
