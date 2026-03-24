import yfinance as yf
import pandas as pd

# Stocks to download
tickers = [
    "SPY",   # S&P 500 ETF
    "QQQ",   # NASDAQ ETF
    "DIA",   # Dow Jones ETF
    "RACE",  # Ferrari
    "EL",    # Estee Lauder
    "MC.PA", # LVMH
    "RMS.PA" # Hermes
]

start_date = "2005-01-01"
end_date = "2025-01-01"

all_data = []

for ticker in tickers:
    print(f"Downloading {ticker}...")
    
    df = yf.download(ticker, start=start_date, end=end_date)
    
    df["Ticker"] = ticker
    df.reset_index(inplace=True)
    
    all_data.append(df)

# Combine all datasets
final_df = pd.concat(all_data)

# Save to CSV
final_df.to_csv("stock_market_20yr_data.csv", index=False)

print("Download complete. File saved as stock_market_20yr_data.csv")