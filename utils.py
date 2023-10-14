import yfinance as yf
# Plotting
import matplotlib as plt


class TimeSeriesData:
    """
    This class creates a TimeSeriesData object using the yfinance library. This object 
    """

    def __init__(self, ticker_name, period='5y', interval='1d'):
        self.ticker_name = ticker_name
        self.period = period
        self.interval = interval
        self._Ticker = yf.Ticker(self.ticker_name)
        self.df = self._Ticker.history(
            period=self.period, interval=self.interval)

    # def _get_data(self):
    #     ticker = yf.Ticker(self.ticker_name)
    #     return ticker.history(period=self.period, interval=self.interval)

    def head(self):
        return self.df.head()

    def plot(self):
        currency = self._Ticker.info['currency']
        title = f'{self.ticker_name} - {self._Ticker.info["longName"]}'
        return self.df['Close'].plot(ylabel=currency, title=title)
