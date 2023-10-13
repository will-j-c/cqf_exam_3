import yfinance as yf

schroders = yf.Ticker('SDR.L')
hist = schroders.history(period='5y', interval='1d')
hist.to_csv('./data/data.csv')