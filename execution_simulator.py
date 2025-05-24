def simulate_execution(df, slippage=0.02):
    df['exec_price'] = df['price'] + df['position'] * slippage
    df['returns'] = df['position'].shift(1) * (df['price'].diff())
    df['exec_returns'] = df['position'].shift(1) * (df['price'].diff() - slippage)
    df['cum_returns'] = df['exec_returns'].cumsum()
    
    df['prev_position'] = df['position'].shift(1)
    df['trade_executed'] = df['position'] != df['prev_position']
    return df

