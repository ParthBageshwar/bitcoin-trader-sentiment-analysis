# Bitcoin Trader Behavior vs Market Sentiment Analysis

## Overview

This project analyzes the relationship between trader performance and Bitcoin market sentiment (Fear vs Greed).

The goal is to identify patterns in trading behavior under different market conditions.

## Datasets Used

1. Bitcoin Fear & Greed Index
2. Hyperliquid Historical Trader Data

## Project Workflow

1. Load trader dataset
2. Load market sentiment dataset
3. Convert timestamps to readable dates
4. Merge both datasets using the date column
5. Analyze trader profit under different sentiment conditions
6. Visualize results using charts

## Key Insights

• Traders tend to earn higher profits during **Greed** market sentiment.

• **Fear markets** often lead to higher losses due to panic trading.

• A small number of traders generate the majority of profits.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## Dataset

Due to GitHub file size limitations, the datasets are hosted on Google Drive.

Download datasets here:

Historical Trader Data:
https://drive.google.com/file/d/1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs/view?usp=drive_link

Fear & Greed Index:
https://drive.google.com/file/d/1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf/view?usp=drive_link