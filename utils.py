import yfinance as yf

class TimeSeriesData:
    """
    This class creates a TimeSeriesData object using the yfinance library. This object 
    """
    def __init__(self, ticker_name, period='5y', interval='1d'):
        self.ticker_name = ticker_name
        self.period = period
        self.interval = interval
        self.df = self._get_data()
    
    def _get_data(self):
        ticker = yf.Ticker(self.ticker_name)
        return ticker.history(period=self.period, interval=self.interval)

    def head(self):
        return self.df.head()