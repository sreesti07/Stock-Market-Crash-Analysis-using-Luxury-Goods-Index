import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load dataset
# -----------------------------

df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values(["Ticker","Date"])

tickers = df["Ticker"].unique()

# -----------------------------
# 1) Daily Change Graph
# -----------------------------

#for ticker in tickers:
    
#    subset = df[df["Ticker"] == ticker]
    
#    plt.figure()
#    plt.plot(subset["Date"], subset["daily_change"])
    
#    plt.title(f"{ticker} Daily Change")
#    plt.xlabel("Date")
#    plt.ylabel("Daily Change (%)")
    
#    plt.show() 


# -----------------------------
# 2) Price Trend
# -----------------------------

for ticker in tickers:
    
    subset = df[df["Ticker"] == ticker]
    
    plt.figure()
    plt.plot(subset["Date"], subset["close"])
    
    plt.title(f"{ticker} Price Trend")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    
    plt.show()