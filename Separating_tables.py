import pandas as pd

# Load dataset
df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_market_20yr_data.csv", on_bad_lines="skip")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Remove rows where Date is missing (usually broken rows)
df = df.dropna(subset=["Date"])

# Ensure Ticker column exists
if "Ticker" not in df.columns:
    raise ValueError("Ticker column not found")

# Move Ticker column to the end
cols = [c for c in df.columns if c != "Ticker"] + ["Ticker"]
df = df[cols]

# Sort dataset
df = df.sort_values(by=["Ticker", "Date"])
 
# Reset index
df = df.reset_index(drop=True)

# Save cleaned dataset
df.to_csv("cleaned_stock_market_data.csv", index=False)

print("Data cleaned and saved as cleaned_stock_market_data.csv"),