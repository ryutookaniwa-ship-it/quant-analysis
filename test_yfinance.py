import yfinance as yf
import pandas as pd

try:
    saizeriya = yf.download("7581.T", period="1mo")
    print("Saizeriya data head:")
    print(saizeriya.head())
    
    skylark = yf.download("3197.T", period="1mo")
    print("\nSkylark data head:")
    print(skylark.head())
except Exception as e:
    print(f"Error fetching stock data: {e}")
