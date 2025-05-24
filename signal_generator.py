def add_mean_reversion_signal(df, window=20, lower=-1, upper=1):
    df['mean'] = df['price'].rolling(window).mean()
    df['std'] = df['price'].rolling(window).std()
    df['z_score'] = (df['price'] - df['mean']) / df['std']
    
    df['position'] = 0
    df.loc[df['z_score'] < lower, 'position'] = 1
    df.loc[df['z_score'] > upper, 'position'] = -1
    df['position'] = df['position'].ffill().fillna(0)
    return df

