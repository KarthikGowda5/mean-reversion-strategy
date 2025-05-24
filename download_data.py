import pandas as pd
import requests

API_KEY = 'EHW59QDFLKWI3MRT'
symbol = 'AAPL'
interval = '1min'

url = f'https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval={interval}&apikey={API_KEY}&outputsize=full&datatype=csv'
df = pd.read_csv(url)
df.to_csv("AAPL_intraday.csv", index=False)

