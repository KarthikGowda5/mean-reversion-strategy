from backtester import Backtester


def run_backtest(data_path, window=20, slippage=0.02, lower_threshold=-1, upper_threshold=1):
    """
    Run a mean reversion backtest on intraday data.

    Args:
        data_path (str): Path to the CSV file containing intraday data
        window (int): Rolling window size for mean/std calculation
        slippage (float): Slippage cost per trade
        lower_threshold (float): Lower z-score threshold for long entry
        upper_threshold (float): Upper z-score threshold for short entry

    Returns:
        pd.DataFrame: Backtest results
    """
    backtester = Backtester(
        data_path=data_path,
        window=window,
        slippage=slippage,
        lower_threshold=lower_threshold,
        upper_threshold=upper_threshold
    )

    df = backtester.run()
    backtester.print_metrics()

    return df


if __name__ == "__main__":
    df = run_backtest("AAPL_intraday.csv")

