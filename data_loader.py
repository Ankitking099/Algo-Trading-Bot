import ccxt
import pandas as pd
import pandas_ta as ta

def get_market_data(symbol='BTC/USDT', timeframe='1h', limit=100):
    exchange = ccxt.binance()
    # Pura data fetch karke dataframe mein convert karna
    bars = exchange.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(bars, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    
    # Custom strategy ke liye indicators add karna
    df.ta.rsi(length=14, append=True)
    df.ta.macd(append=True)
    
    return df

data = get_market_data()
print(data.tail())