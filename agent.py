def ai_trading_strategy(df):
    latest_data = df.iloc[-1]
    rsi = latest_data['RSI_14']
    
    # Ek basic strategy logic
    if rsi < 30:
        return "SIGNAL: BUY (Market is Oversold)"
    elif rsi > 70:
        return "SIGNAL: SELL (Market is Overbought)"
    else:
        return "SIGNAL: HOLD"

signal = ai_trading_strategy(data)
print(f"Current Action: {signal}")