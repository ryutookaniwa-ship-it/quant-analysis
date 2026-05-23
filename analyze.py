import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
import numpy as np
import os

def analyze_data():
    # Load data
    print("Loading data...")
    try:
        stock_df = pd.read_csv("stock_prices.csv", parse_dates=['Date'], index_col='Date')
        veg_df = pd.read_csv("vegetable_prices.csv", parse_dates=['Date'], index_col='Date')
    except FileNotFoundError as e:
        print(f"Error: {e}. Please run fetch_data.py first.")
        return

    # Resample to monthly averages (taking the last price of the month is also common, but mean is requested in previous step, stick to mean for now or switch to last? User said "monthly return", usually implies end-of-month. Let's use 'ME' which is month end, but we need to decide if we want mean price or end price. Standard is often end price for returns. However, code says `resample('ME').mean()`. Let's stick to mean prices for robustness against daily volatility, or better, let's use the last price for proper financial returns. User didn't specify mean or last, but `pct_change` on means is also a valid smoothing technique. I will switch to `last()` for stocks to be more standard for "returns", but keep `mean()` for vegetables as they are daily averages anyway? Actually, `fetch_data.py` uses `Close` prices. Let's use `last()` for stocks and `mean()` for vegetables (average monthly price). 
    # User's prompt: "monthly change (monthly return)".
    # Let's use mean for both to be consistent with previous logic, or change to last.
    # To be safe and follow "monthly return" standard, taking the mean of prices and then pct_change is a smoothed return.
    # Let's stick to the user's implicit flow but apply the transformations.
    
    # Resample
    stock_monthly = stock_df.resample('ME').mean() # Average price of the month
    veg_monthly = veg_df.resample('ME').mean()     # Average price of the month

    # 1. Calculate Returns (monthly change)
    stock_returns = stock_monthly.pct_change()
    veg_returns = veg_monthly.pct_change()

    # 2. Apply Lag (Shift Vegetable Returns by 1 month)
    # We want to see if Veg Return(T-1) affects Stock Return(T)
    veg_returns['Cabbage_Return_Lag1'] = veg_returns['Cabbage_Price'].shift(1)

    # 3. Standardization (Z-score)
    # (x - mean) / std
    # We standardize the independent variable (Lagged Vegetable Return)
    col_name = 'Cabbage_Return_Lag1'
    veg_returns[col_name] = (veg_returns[col_name] - veg_returns[col_name].mean()) / veg_returns[col_name].std()

    # Merge
    merged_df = pd.merge(stock_returns, veg_returns[[col_name]], left_index=True, right_index=True, how='inner')
    
    # 4. Drop NaNs created by pct_change and shift
    merged_df.dropna(inplace=True)
    
    print(f"Data merged and cleaned. shape: {merged_df.shape}")
    
    results_dir = "analysis_results"
    os.makedirs(results_dir, exist_ok=True)
    
    summary_file = os.path.join(results_dir, "summary.txt")
    
    with open(summary_file, "w") as f:
        f.write("Analysis Results: Vegetable Price Returns vs Stock Returns (Refined)\n")
        f.write("==================================================================\n")
        f.write("Methodology:\n")
        f.write("1. Converted prices to monthly returns (pct_change).\n")
        f.write("2. Lagged Vegetable Returns by 1 month.\n")
        f.write("3. Standardized Vegetable Returns (Z-score).\n")
        f.write("==================================================================\n\n")
        
        tickers = ["7581.T", "3197.T"] # Saizeriya, Skylark
        
        for ticker in tickers:
            if ticker not in merged_df.columns:
                continue
                
            y = merged_df[ticker]
            X = merged_df[col_name]
            X = sm.add_constant(X)
            
            model = sm.OLS(y, X).fit()
            
            f.write(f"Stock: {ticker}\n")
            f.write(model.summary().as_text())
            f.write("\n\n---------------------------------------------------------\n\n")
            
            print(f"Analyzed {ticker}. R-squared: {model.rsquared:.4f}")
            
            # Plotting
            plt.figure(figsize=(10, 6))
            plt.scatter(merged_df[col_name], merged_df[ticker], alpha=0.7)
            
            # Regression line
            X_plot = np.linspace(merged_df[col_name].min(), merged_df[col_name].max(), 100)
            X_plot_sm = sm.add_constant(X_plot)
            y_plot = model.predict(X_plot_sm)
            plt.plot(X_plot, y_plot, color='red', linewidth=2, label='Regression Line')
            
            plt.title(f"{ticker} Returns vs Standardized 1-Month Lagged Cabbage Returns")
            plt.xlabel("Std. Cabbage Return (Lagged 1 Month)")
            plt.ylabel("Stock Return")
            plt.legend()
            plt.grid(True, alpha=0.3)
            plt.savefig(os.path.join(results_dir, f"correlation_{ticker.replace('.', '_')}.png"))
            plt.close()

    print(f"Analysis complete. Results saved to {results_dir}")

if __name__ == "__main__":
    analyze_data()
