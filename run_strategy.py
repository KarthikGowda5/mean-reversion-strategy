#!/usr/bin/env python3
"""
Standalone Mean Reversion Strategy - No external dependencies required
"""
import csv
from datetime import datetime
from collections import deque
import math

def load_csv(file_path):
    """Load CSV data into list of dicts"""
    data = []
    with open(file_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append({
                'timestamp': row['timestamp'],
                'price': float(row['close'])
            })
    return sorted(data, key=lambda x: x['timestamp'])

def calculate_stats(values):
    """Calculate mean and standard deviation"""
    n = len(values)
    if n == 0:
        return 0, 0
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n
    std = math.sqrt(variance) if variance > 0 else 0
    return mean, std

def mean_reversion_strategy(data, window=20, lower=-1, upper=1, slippage=0.02):
    """
    Implement mean reversion strategy
    - Buy when z-score < lower (price is below mean)
    - Sell when z-score > upper (price is above mean)
    """
    results = []
    price_window = deque(maxlen=window)
    position = 0
    prev_position = 0

    for i, row in enumerate(data):
        price = row['price']
        price_window.append(price)

        # Calculate rolling mean and std
        if len(price_window) == window:
            mean, std = calculate_stats(price_window)
            z_score = (price - mean) / std if std > 0 else 0

            # Generate signals
            if z_score < lower:
                position = 1  # Long
            elif z_score > upper:
                position = -1  # Short
            # else: maintain current position
        else:
            mean = std = z_score = 0
            position = 0

        # Calculate returns
        if i > 0:
            price_change = price - data[i-1]['price']
            returns = prev_position * price_change
            exec_returns = prev_position * price_change - abs(prev_position) * slippage
        else:
            returns = exec_returns = 0

        trade_executed = (position != prev_position)

        results.append({
            'timestamp': row['timestamp'],
            'price': price,
            'mean': mean,
            'std': std,
            'z_score': z_score,
            'position': position,
            'returns': returns,
            'exec_returns': exec_returns,
            'trade_executed': trade_executed
        })

        prev_position = position

    return results

def calculate_performance(results):
    """Calculate performance metrics"""
    # Calculate cumulative returns
    cum_returns = 0
    exec_returns_list = []
    cum_returns_list = []

    for r in results:
        cum_returns += r['exec_returns']
        cum_returns_list.append(cum_returns)
        if r['exec_returns'] != 0:
            exec_returns_list.append(r['exec_returns'])

    # Final PnL
    final_pnl = cum_returns

    # Sharpe Ratio (annualized, assuming 1-minute bars, 252 trading days, 390 minutes per day)
    if exec_returns_list:
        mean_return = sum(exec_returns_list) / len(exec_returns_list)
        variance = sum((r - mean_return) ** 2 for r in exec_returns_list) / len(exec_returns_list)
        std_return = math.sqrt(variance) if variance > 0 else 0
        if std_return > 0:
            sharpe = (mean_return / std_return) * math.sqrt(252 * 390)
        else:
            sharpe = 0
    else:
        sharpe = 0

    # Max Drawdown
    peak = cum_returns_list[0] if cum_returns_list else 0
    max_dd = 0
    for cr in cum_returns_list:
        if cr > peak:
            peak = cr
        drawdown = cr - peak
        if drawdown < max_dd:
            max_dd = drawdown

    # Win Rate
    wins = sum(1 for r in exec_returns_list if r > 0)
    win_rate = wins / len(exec_returns_list) if exec_returns_list else 0

    # Trade Count
    trade_count = sum(1 for r in results if r['trade_executed'])

    return {
        "Final PnL": final_pnl,
        "Sharpe Ratio": sharpe,
        "Max Drawdown": max_dd,
        "Win Rate": win_rate,
        "Trade Count": trade_count
    }

def main():
    print("=" * 60)
    print("MEAN REVERSION TRADING STRATEGY - BACKTEST RESULTS")
    print("=" * 60)
    print("\nLoading data...")

    data = load_csv("AAPL_intraday.csv")
    print(f"Loaded {len(data)} data points")
    print(f"Date range: {data[0]['timestamp']} to {data[-1]['timestamp']}")

    print("\nRunning backtest...")
    print("Parameters:")
    print("  - Window: 20 periods")
    print("  - Entry threshold: z-score < -1 (long) or z-score > 1 (short)")
    print("  - Slippage: 0.02 per trade")

    results = mean_reversion_strategy(data, window=20, slippage=0.02)

    print("\nCalculating performance metrics...")
    metrics = calculate_performance(results)

    print("\n" + "=" * 60)
    print("STRATEGY PERFORMANCE METRICS")
    print("=" * 60)
    for k, v in metrics.items():
        print(f"{k:20s}: {v:12.4f}")
    print("=" * 60)

    # Show some sample trades
    trades = [r for r in results if r['trade_executed'] and r['position'] != 0][:10]
    if trades:
        print("\nFirst 10 trades:")
        print(f"{'Timestamp':<20} {'Price':>10} {'Z-Score':>10} {'Position':>10}")
        print("-" * 60)
        for trade in trades:
            print(f"{trade['timestamp']:<20} {trade['price']:>10.2f} {trade['z_score']:>10.2f} {trade['position']:>10}")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
