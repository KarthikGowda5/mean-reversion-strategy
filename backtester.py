from data_loader import load_intraday_data
from signal_generator import add_mean_reversion_signal
from execution_simulator import simulate_execution
from performance import evaluate_performance
import pandas as pd


class Backtester:
    """
    A backtester for mean reversion trading strategies.

    Attributes:
        data_path (str): Path to the CSV file containing intraday data
        window (int): Rolling window size for mean/std calculation
        slippage (float): Slippage cost per trade
        lower_threshold (float): Lower z-score threshold for long entry
        upper_threshold (float): Upper z-score threshold for short entry
    """

    def __init__(self, data_path, window=20, slippage=0.02, lower_threshold=-1, upper_threshold=1):
        self.data_path = data_path
        self.window = window
        self.slippage = slippage
        self.lower_threshold = lower_threshold
        self.upper_threshold = upper_threshold
        self.results = None
        self.metrics = None

    def run(self):
        """
        Execute the full backtesting pipeline.

        Returns:
            pd.DataFrame: DataFrame with signals, positions, and returns
        """
        # Load data
        df = load_intraday_data(self.data_path)

        # Generate signals
        df = add_mean_reversion_signal(
            df,
            window=self.window,
            lower=self.lower_threshold,
            upper=self.upper_threshold
        )

        # Simulate execution
        df = simulate_execution(df, slippage=self.slippage)

        # Evaluate performance
        self.metrics = evaluate_performance(df)
        self.results = df

        return df

    def print_metrics(self):
        """Print strategy performance metrics."""
        if self.metrics is None:
            print("No metrics available. Run backtest first.")
            return

        print("\nStrategy Performance Metrics:")
        for k, v in self.metrics.items():
            print(f"{k}: {v:.4f}")

    def get_metrics(self):
        """
        Get performance metrics as a dictionary.

        Returns:
            dict: Performance metrics
        """
        return self.metrics

    def get_results(self):
        """
        Get full backtest results.

        Returns:
            pd.DataFrame: Complete results with all intermediate calculations
        """
        return self.results
