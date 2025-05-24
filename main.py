from data_loader import load_intraday_data
from signal_generator import add_mean_reversion_signal
from execution_simulator import simulate_execution
from performance import evaluate_performance

def run_backtest(data_path, window=20, slippage=0.02):
    df = load_intraday_data(data_path)
    df = add_mean_reversion_signal(df, window)
    df = simulate_execution(df, slippage)
    
    metrics = evaluate_performance(df)
    print("\nStrategy Performance Metrics:")
    for k, v in metrics.items():
        print(f"{k}: {v:.4f}")
    
    return df

if __name__ == "__main__":
    df = run_backtest("AAPL_intraday.csv")

