import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(["Ticker","Date"])

tickers = df["Ticker"].unique()

for ticker in tickers:

    subset = df[df["Ticker"] == ticker]

    plt.figure()
    plt.plot(subset["Date"], subset["volatility"])

    plt.title(f"{ticker} Volatility Trend")
    plt.xlabel("Date")
    plt.ylabel("Volatility")

    plt.show()