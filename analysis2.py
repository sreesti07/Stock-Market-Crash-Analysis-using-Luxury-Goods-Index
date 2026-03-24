# ============================================
# STOCK MARKET CRASH DETECTION SCRIPT
# ============================================

import pandas as pd

# --------------------------------------------
# 1. Load Dataset
# --------------------------------------------
df = pd.read_csv("C:/Users/srees/OneDrive/Documents/Stock_market/stock_analysis_data.csv")

# Convert date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Sort values for proper time order
df = df.sort_values(["Ticker", "Date"])


# --------------------------------------------
# 2. Define Crash Thresholds
# --------------------------------------------

# Crash levels
df["crash_warning"] = df["daily_change"] <= -3
df["crash_event"] = df["daily_change"] <= -5
df["extreme_crash"] = df["daily_change"] <= -10


# --------------------------------------------
# 3. Identify Worst Crash Days
# --------------------------------------------

worst_crashes = df.sort_values("daily_change").head(20)

print("\nTop 20 Worst Crash Days")
print(worst_crashes[["Ticker","Date","daily_change","volatility"]])


# --------------------------------------------
# 4. Detect Continuous Crash Periods
# --------------------------------------------

# Mark crash days
df["crash_flag"] = df["daily_change"] <= -5

# Detect crash periods
df["crash_group"] = (df["crash_flag"] != df["crash_flag"].shift()).cumsum()

crash_periods = df[df["crash_flag"]].groupby("crash_group").agg(
    ticker=("Ticker","first"),
    start_date=("Date","min"),
    end_date=("Date","max"),
    duration_days=("Date","count"),
    worst_drop=("daily_change","min"),
    avg_volatility=("volatility","mean")
).reset_index(drop=True)

print("\nDetected Crash Periods")
print(crash_periods)


# --------------------------------------------
# 5. Find Years With Most Crashes
# --------------------------------------------

df["year"] = df["Date"].dt.year

crash_by_year = df[df["crash_flag"]].groupby("year").size()

print("\nCrash Frequency by Year")
print(crash_by_year)


# --------------------------------------------
# 6. Save Results for Dashboard
# --------------------------------------------

worst_crashes.to_csv("worst_crash_days.csv", index=False)
crash_periods.to_csv("crash_periods_summary.csv", index=False)
df.to_csv("stock_crash_analysis_full.csv", index=False)

print("\nFiles generated:")
print("worst_crash_days.csv")
print("crash_periods_summary.csv")
print("stock_crash_analysis_full.csv")