import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(["Ticker","Date"])

tickers = df["Ticker"].unique()

for ticker in tickers:

    subset = df[df["Ticker"] == ticker]

    crashes = subset[subset["daily_change"] <= -5]

    plt.figure()
    plt.scatter(crashes["Date"], crashes["daily_change"])

    plt.title(f"{ticker} Crash Timeline")
    plt.xlabel("Date")
    plt.ylabel("Daily Change (%)")

    plt.show()