import numpy as np

def sharpe_ratio(returns):
    return returns.mean() / returns.std() * (252 * 390)**0.5

def max_drawdown(cum_returns):
    peak = cum_returns.cummax()
    drawdown = cum_returns - peak
    return drawdown.min()

def evaluate_performance(df):
    final_pnl = df['cum_returns'].iloc[-1]
    sharpe = sharpe_ratio(df['exec_returns'].dropna())
    drawdown = max_drawdown(df['cum_returns'])
    win_rate = (df['exec_returns'] > 0).mean()
    trade_count = df['trade_executed'].sum()
    
    return {
        "Final PnL": final_pnl,
        "Sharpe Ratio": sharpe,
        "Max Drawdown": drawdown,
        "Win Rate": win_rate,
        "Trade Count": trade_count
    }

