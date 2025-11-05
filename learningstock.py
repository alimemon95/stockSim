import datetime as dt
import pandas as pd
import pandas_market_calendars as mcal
import yfinance as yf

end = dt.datetime(2025,11,4)
start = dt.datetime(2025,6,1)

stockList = [
    'AAPL',  # Apple
    'MSFT',  # Microsoft
    'GOOGL', # Alphabet (Google)
    'AMZN',  # Amazon
    'NVDA',  # NVIDIA
    'META',  # Meta (Facebook)
    'TSLA',  # Tesla
    'BRK-B', # Berkshire Hathaway
    'JPM',   # JPMorgan Chase
    'JNJ',   # Johnson & Johnson
    'V',     # Visa
    'PG',    # Procter & Gamble
    'XOM',   # Exxon Mobil
    'UNH',   # UnitedHealth
    'HD'     # Home Depot
]

df = yf.download(stockList, start=start, end=end, auto_adjust=True, group_by="ticker")

def dca(stock,frequency,start,end,amount):
  avgTemp = (df[stock]['Open'] + df[stock]['Close'])/2
  avg = avgTemp[start:end]
  days = avg.index.tolist()
  skibidi = avg.values.tolist()    
  print(skibidi[1])
  assetCount = 0
  count = frequency
  fp = 0
  days = 0
  for i in avg:
    if count == frequency:
      assetCount += amount/i
      count = 0
      days+=1
    count += 1
    fp = i
  return assetCount, fp, days

stock = 'NVDA'
investAmt = 100
frequencyInvested = 5

dca1, dca2, dca3 = dca(stock,frequencyInvested,start,end,investAmt)

invested = dca3*investAmt
finalInvested = dca1*dca2

print(dca1, dca2, dca3)
print("assetcount = " + str(dca1))
print("portfolio value at end = " + str(finalInvested))
print("Invested = " + str(invested))
print("percent return = " + str(((finalInvested-invested)/(invested))*100))