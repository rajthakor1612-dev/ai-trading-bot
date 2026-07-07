import pandas as pd
def analyze_market(closes):
    s=pd.Series(closes)
    ema9=s.ewm(span=9,adjust=False).mean().iloc[-1]
    ema20=s.ewm(span=20,adjust=False).mean().iloc[-1]
    d=s.diff();g=d.clip(lower=0).rolling(14).mean();l=(-d.clip(upper=0)).rolling(14).mean()
    rsi=(100-(100/(1+g/l))).iloc[-1]
    macd=s.ewm(span=12,adjust=False).mean()-s.ewm(span=26,adjust=False).mean()
    sig=macd.ewm(span=9,adjust=False).mean()
    score=(1 if ema9>ema20 else -1)+(1 if rsi<70 else -1)+(1 if macd.iloc[-1]>sig.iloc[-1] else -1)
    txt='BUY' if score>0 else 'SELL' if score<0 else 'HOLD'
    print(f'Price:{closes[-1]:.2f}\nEMA9:{ema9:.2f}\nEMA20:{ema20:.2f}\nRSI:{rsi:.2f}\nMACD:{macd.iloc[-1]:.2f}\nSignal:{sig.iloc[-1]:.2f}')
    print('AI Signal:',txt)
