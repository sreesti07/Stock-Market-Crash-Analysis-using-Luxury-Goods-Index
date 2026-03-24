
import pandas as pd

# Load dataset exported from SQL
df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data.csv")

# Ensure date column is datetime
df["Date"] = pd.to_datetime(df["Date"])

# Define crash conditions
# crash_flag = 1 if daily change is <= -5%, else 0
df["crash_flag"] = (df["daily_change"] <= -5).astype(int)

# Identify crash events
crash_events = df[df["crash_flag"] == 1]

# Sort by worst crashes
crash_events = crash_events.sort_values(by="daily_change")

# Display top crash events
print("Top Crash Events:")
print(crash_events[["Ticker", "Date", "daily_change", "volatility"]].head(20))

# Count crashes per stock
crash_count = df.groupby("Ticker")["crash_flag"].sum().reset_index()
crash_count.columns = ["Ticker", "total_crashes"]

print("\nCrash Count Per Stock:")
print(crash_count)

# Save crash dataset for dashboard or further analysis
crash_events.to_csv("crash_events_detected.csv", index=False)