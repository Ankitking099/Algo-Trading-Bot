import yfinance as yf
import pandas as pd
from backtesting import Backtest, Strategy
from backtesting.lib import crossover

# 1. Pichle 2 saal ka daily data fetch karna
print("Data fetch ho raha hai...")
data = yf.download("BTC-USD", period="2y", interval="1d")

# yfinance kabhi kabhi MultiIndex columns return kar sakta hai;
# Backtesting library ko flat OHLCV columns chahiye.
if isinstance(data.columns, pd.MultiIndex):
    data.columns = data.columns.get_level_values(-1)

# Sirf required columns uthao aur NA rows hatao
data = data.loc[:, ["Open", "High", "Low", "Close", "Volume"]].dropna()

# 2. Simple Moving Average (SMA) function banana
def SMA(values, n):
    return pd.Series(values).rolling(n).mean()

# 3. Apni Strategy Define Karna
class MySmaCrossStrategy(Strategy):
    n1 = 10  # Short-term trend (10 din)
    n2 = 30  # Long-term trend (30 din)

    def init(self):
        # Yahan hum apne indicators calculate karte hain
        self.sma1 = self.I(SMA, self.data.Close, self.n1)
        self.sma2 = self.I(SMA, self.data.Close, self.n2)

    def next(self):
        # Yahan Buy/Sell ka logic lagta hai
        # Agar short SMA, long SMA ko neeche se upar cross kare -> BUY
        if crossover(self.sma1, self.sma2):
            self.buy()
        
        # Agar short SMA, long SMA ko upar se neeche cross kare -> SELL
        elif crossover(self.sma2, self.sma1):
            self.position.close()

# 4. Backtest Run Karna
# Initial capital $10,000 aur commission 0.2% set kiya hai
bt = Backtest(data, MySmaCrossStrategy, cash=10000, commission=.002)

# Result print karna aur chart open karna
stats = bt.run()
print(stats)
bt.plot() # Ye browser mein ek interactive chart open karega