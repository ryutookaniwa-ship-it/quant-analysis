# Quantitative Analysis

Automated data collection and analysis pipeline for stock prices and agricultural commodity prices.

## Overview

Built a data pipeline and analysis framework to:
- Fetch historical stock price data (via yfinance API)
- Scrape agricultural commodity prices (MAFF - Ministry of Agriculture, Forestry and Fisheries)
- Generate statistical analysis reports with visualizations

## Pipeline

```
Data Collection → Statistical Analysis → Report Generation
     ↓                    ↓                      ↓
  fetch_data.py      analyze.py          generate_report.py
  (yfinance/MAFF)    (trends, vol,       (markdown + plots)
                      correlation)
```

## Features

- **Multi-source data integration**: Stock prices (yfinance) + vegetable prices (MAFF)
- **Automated report generation**: Statistical summaries in markdown format
- **Price trend analysis**: Moving averages, volatility, correlation matrices

## Project Structure

```
fetch_data.py          # Data collection from APIs
analyze.py             # Statistical analysis
generate_report.py     # Report generation
requirements.txt       # Dependencies
report.md              # Generated analysis report
```

## Tech Stack

Python, yfinance, pandas, matplotlib, BeautifulSoup
