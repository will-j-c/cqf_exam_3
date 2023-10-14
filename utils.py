# Data
import yfinance as yf
# Plotting
import matplotlib.pyplot as plt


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

    def head(self):
        return self.df.head()

    def plot(self):
        # Credit to this article for the basic flow for this method https://medium.com/analytics-vidhya/visualizing-historical-stock-price-and-volume-from-scratch-46029b2c5ef9
        currency = self._Ticker.info['currency']
        title = f'{self.ticker_name} - {self._Ticker.info["longName"]}'
        fig, axes = plt.subplots(2, 1, gridspec_kw={'height_ratios': [3, 1]})
        fig.tight_layout(pad=3)
        close = self.df['Close']
        vol = self.df['Volume']

        #Set the axis
        plot_price = axes[0]
        plot_vol = axes[1]

        # Plot the charts
        plot_price.plot(close)
        plot_vol.bar(vol.index, vol, width=15, color='darkgrey')
        # Move the ticks to the right
        plot_price.yaxis.tick_right()
        plot_vol.yaxis.tick_right()

        # Set the labels
        plot_price.set_ylabel(f'{currency}')
        plot_price.yaxis.set_label_position('right')
        plot_vol.set_ylabel('Volume')
        plot_vol.yaxis.set_label_position('right')

        # Set the grid lines
        plot_price.grid(axis='y', color='gainsboro', linestyle='-', linewidth=0.5)
        plot_vol.grid(axis='y', color='gainsboro', linestyle='-', linewidth=0.5)

        # Remove the top left borders
        for plot in [plot_price, plot_vol]:
            plot.spines['top'].set_visible(False)
            plot.spines['left'].set_visible(False)
            plot.spines['left'].set_color('grey')
            plot.spines['bottom'].set_color('grey')

        fig.suptitle(title)
        plt.show()

    def describe(self):
        return self.df.describe()
