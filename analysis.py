import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
#  Load datasets
trader_data = pd.read_csv("historical_data.csv")
sentiment_data = pd.read_csv("fear_greed_index.csv")

print("Trader Data Preview")
print(trader_data.head())

print("\nSentiment Data Preview")
print(sentiment_data.head())

# Convert timestamp
# trader timestamp is in milliseconds
trader_data['Date'] = pd.to_datetime(trader_data['Timestamp'], unit='ms').dt.date

# sentiment dataset date
sentiment_data['Date'] = pd.to_datetime(sentiment_data['date']).dt.date

#  Merge datasets
merged_data = pd.merge(trader_data, sentiment_data, on="Date", how="left")

print("\nMerged Data Preview")
print(merged_data.head())

#  Clean Data
merged_data['Closed PnL'] = pd.to_numeric(merged_data['Closed PnL'], errors='coerce')
merged_data = merged_data.dropna(subset=['Closed PnL'])

#  Profit vs Sentiment
profit_by_sentiment = merged_data.groupby("classification")["Closed PnL"].mean()

print("\nAverage Profit by Sentiment")
print(profit_by_sentiment)

# Visualization
plt.figure()

sns.boxplot(
    x="classification",
    y="Closed PnL",
    data=merged_data
)

plt.title("Trader Profit vs Market Sentiment")
plt.xlabel("Market Sentiment")
plt.ylabel("Closed Profit/Loss")

plt.show()

#  Trade Counts
plt.figure()

sns.countplot(
    x="classification",
    data=merged_data
)

plt.title("Number of Trades by Market Sentiment")

plt.show()

# Top Traders
top_traders = merged_data.groupby("Account")["Closed PnL"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Traders")
print(top_traders)

plt.figure()

top_traders.plot(kind="bar")

plt.title("Top 10 Traders by Profit")
plt.ylabel("Total Profit")

plt.show()

#  Save merged dataset
merged_data.to_csv("final_analysis_data.csv", index=False)

print("\nAnalysis Completed Successfully")