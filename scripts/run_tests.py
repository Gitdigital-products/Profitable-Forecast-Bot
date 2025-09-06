# scripts/run_tests.py

import subprocess
import sys
from backtest.backtester import Backtester
from backtest.metrics import cumulative_returns, max_drawdown, sharpe_ratio, per_trade_stats
from examples.run_backtest import run_demo
from scripts.backtest_all import main as sweep_main

def run_pytest():
    print("\n=== Running Pytest ===")
    result = subprocess.run([sys.executable, "-m", "pytest", "--maxfail=1", "--disable-warnings", "-v"], capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print("Pytest failed!")
        return False
    return True

def run_demo_backtest():
    print("\n=== Running Demo Backtest ===")
    demo_out = run_demo()
    print("Demo backtest completed.")
    return demo_out

def run_sweep_test():
    print("\n=== Running Multi-Symbol Sweep Test ===")
    # temporarily override sys.argv to simulate CLI call
    sys.argv = ["backtest_all.py", "--symbols", "BTC-USD", "ETH-USD", "--history", "90", "--horizon", "7", "--capital", "10000"]
    sweep_main()
    print("Sweep test completed.")

def summarize_metrics(trade_result):
    print("\n=== Metrics Summary ===")
    equity_curve = trade_result.get('equity_curve', [])
    trade_log = trade_result.get('trade_log', [])
    print("Cumulative Returns:", cumulative_returns(equity_curve))
    print("Max Drawdown:", max_drawdown(equity_curve))
    print("Sharpe Ratio:", sharpe_ratio(equity_curve))
    print("Per-Trade Stats:", per_trade_stats(trade_log))

if __name__ == "__main__":
    all_passed = run_pytest()
    demo_out = run_demo_backtest()
    run_sweep_test()
    summarize_metrics(demo_out['results'])
    print("\n=== ProfitSight Test Runner Completed ===")
    if all_passed:
        print("All unit tests passed!")
    else:
        print("Some unit tests failed. Check above logs.")