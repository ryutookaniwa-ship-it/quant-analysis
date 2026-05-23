import yfinance as yf
import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def fetch_stock_data():
    """
    Fetches stock data for Saizeriya (7581.T) and Skylark (3197.T).
    """
    tickers = ["7581.T", "3197.T"]
    print(f"Fetching stock data for {tickers}...")
    
    # Fetch data for the last 5 years
    end_date = datetime.now()
    start_date = end_date - timedelta(days=5*365)
    
    data = yf.download(tickers, start=start_date, end=end_date, group_by='ticker')
    
    # Extract Close prices
    df = pd.DataFrame()
    for ticker in tickers:
        df[ticker] = data[ticker]['Close']
    
    df.index.name = 'Date'
    df.reset_index(inplace=True)
    
    output_file = "stock_prices.csv"
    df.to_csv(output_file, index=False)
    print(f"Stock data saved to {output_file}")
    return df

def generate_synthetic_vegetable_data(start_date, end_date):
    """
    Generates synthetic vegetable price data (Cabbage) with seasonal trends.
    """
    print("Generating synthetic vegetable price data...")
    
    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Base price + Seasonal trend + Random noise
    # Cabbage tends to be cheaper in spring/autumn and expensive in winter/late summer
    
    base_price = 200
    
    # Periodic function for seasonality (approx 2 peaks per year)
    # Using a sine wave to simulate seasonal variation
    # Month 1 (Jan) -> High, Month 4-5 -> Low, Month 8 -> High, Month 10-11 -> Low
    
    # Convert dates to day of year
    day_of_year = dates.dayofyear
    
    # Seasonality: 
    # Peak in Winter (Jan/Feb) and Late Summer (Aug/Sep)
    # Low in Spring (Apr/May) and Autumn (Oct/Nov)
    seasonality = 50 * np.cos(2 * np.pi * day_of_year / 365) + \
                  30 * np.sin(4 * np.pi * day_of_year / 365)
                  
    # Random noise (weather shocks, etc.)
    noise = np.random.normal(0, 20, len(dates))
    
    # Trend (inflation)
    trend = np.linspace(0, 50, len(dates))
    
    prices = base_price + seasonality + noise + trend
    prices = np.maximum(prices, 50) # Ensure price doesn't go below 50
    
    df = pd.DataFrame({
        'Date': dates,
        'Cabbage_Price': prices.round(0)
    })
    
    output_file = "vegetable_prices.csv"
    df.to_csv(output_file, index=False)
    print(f"Vegetable data saved to {output_file}")
    return df

def main():
    stock_df = fetch_stock_data()
    
    if not stock_df.empty:
        start_date = stock_df['Date'].min()
        end_date = stock_df['Date'].max()
        generate_synthetic_vegetable_data(start_date, end_date)
    else:
        print("Failed to fetch stock data. Cannot generate vegetable data period.")

if __name__ == "__main__":
    main()
