import requests
BASE='https://api.binance.com/api/v3'
def get_live_price(symbol):
    return float(requests.get(f'{BASE}/ticker/price?symbol={symbol}').json()['price'])
def get_candles(symbol,interval='5m',limit=100):
    d=requests.get(f'{BASE}/klines?symbol={symbol}&interval={interval}&limit={limit}').json()
    return [float(x[4]) for x in d]
