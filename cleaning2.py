import pandas as pd

# Load the messy dataset
df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/cleaned_stock_market_data.csv")

# List of tickers in order of column groups
tickers = ["SPY", "QQQ", "DIA", "RACE", "EL", "MC.PA", "RMS.PA"]

cleaned_data = []

for i, ticker in enumerate(tickers):

    suffix = "" if i == 0 else f".{i}"

    temp = pd.DataFrame({
        "Date": df["Date"],
        "Open": df[f"Open{suffix}"],
        "High": df[f"High{suffix}"],
        "Low": df[f"Low{suffix}"],
        "Close": df[f"Close{suffix}"],
        "Volume": df[f"Volume{suffix}"],
        "Ticker": ticker
    })

    cleaned_data.append(temp)

# Combine all tickers
final_df = pd.concat(cleaned_data)

# Remove empty rows
final_df = final_df.dropna(subset=["Close"])

# Save normalized dataset
final_df.to_csv("normalized_stock_data.csv", index=False)

print("Data successfully converted to normalized format.")