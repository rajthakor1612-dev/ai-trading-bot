from market_data import get_live_price,get_candles
from indicators import analyze_market
print("AI Trading Bot V8")
while True:
    print("\n1.Live Price\n2.AI Analysis\n3.Exit")
    c=input("Choice: ")
    if c=="1":
        coin=input("BTC/ETH: ").upper()
        s="BTCUSDT" if coin=="BTC" else "ETHUSDT" if coin=="ETH" else None
        if not s: print("Invalid"); continue
        print(get_live_price(s))
    elif c=="2":
        coin=input("BTC/ETH: ").upper()
        s="BTCUSDT" if coin=="BTC" else "ETHUSDT" if coin=="ETH" else None
        if not s: print("Invalid"); continue
        analyze_market(get_candles(s))
    elif c=="3":
        break
