import pandas as pd

def load_intraday_data(file_path: str):
    df = pd.read_csv(file_path, parse_dates=["timestamp"])
    df = df.sort_values("timestamp")
    df['price'] = df['close']  # Use close as proxy for mid-price
    return df

