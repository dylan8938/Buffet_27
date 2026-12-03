#Run "pip install yfinance" in a terminal

import yfinance as yf
setlist = ["AMZN", "NIKE", "AAPL", "F", "DIS", "FDX", "DASH", "CMG", "EBAY", "WMT"]
for x in range(0,10):
    stock = yf.Ticker(setlist[x])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
    print(info["longName"])
    print(info["website"])
    print("GOOGL Current Price:", current_price)