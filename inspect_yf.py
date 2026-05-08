import yfinance as yf
import pandas as pd

data = yf.download('BTC-USD', period='2y', interval='1d')
print(type(data))
print(data.columns)
print(data.head(2))
