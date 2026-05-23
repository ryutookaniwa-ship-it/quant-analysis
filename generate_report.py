import os

def generate_report():
    results_dir = "analysis_results"
    summary_file = os.path.join(results_dir, "summary.txt")
    
    if not os.path.exists(summary_file):
        print("Analysis summary not found. Run analyze.py first.")
        return

    with open(summary_file, "r") as f:
        summary_text = f.read()
        
    report_content = f"""# Vegetable Price vs Restaurant Stock Price Analysis Report (Refined)

## Executive Summary
This report analyzes the correlation between the **monthly returns** of Cabbage prices and the **monthly returns** of major Italian restaurant chains: **Saizeriya (7581.T)** and **Skylark (3197.T)**.

The analysis tests the hypothesis that **vegetable price fluctuations have a delayed impact on stock returns**, specifically looking at a **1-month lag**.

> [!NOTE]
> Vegetable price data is synthetic (generated based on seasonal trends) for demonstration purposes. Stock data is real (from Yahoo Finance).

## Methodology (Refined)

To address potential autocorrelation and spurious regression issues in the initial analysis, the following improvements were made:

1.  **Stationarity (Returns)**: 
    -   Converted both Stock Prices and Vegetable Prices to **Monthly Returns** (Percentage Change) to make the time series stationary.
    -   Formula: `(Price_t - Price_{{t-1}}) / Price_{{t-1}}`

2.  **Lag**:
    -   Applied a **1-Month Lag** to Vegetable Returns.
    -   We analyze the impact of *Last Month's* Vegetable Return on *This Month's* Stock Return.

3.  **Standardization**:
    -   Standardized the Lagged Vegetable Returns using **Z-score** normalization.
    -   Formula: `(X - mean) / std`
    -   This allows for easier interpretation of the regression coefficient (impact of a 1-standard-deviation shock).

## Results

### Regression Summary
```text
{summary_text}
```

### Visualizations

#### Saizeriya (7581.T)
![Saizeriya Correlation](analysis_results/correlation_7581_T.png)

#### Skylark (3197.T)
![Skylark Correlation](analysis_results/correlation_3197_T.png)

## Interpretation & Conclusion

Based on the synthetic vegetable data:

-   **Coefficient (coef)**: Represents the change in Stock Return for a **1-standard-deviation increase** in Vegetable Return (from the previous month).
    -   A negative coefficient implies that rising vegetable costs lead to lower stock returns.
-   **P-value (P>|t|)**: Indicates statistical significance. A value < 0.05 suggests a significant relationship.
-   **R-squared**: Measures how much of the variance in stock returns is explained by the lagged vegetable returns.

*Note: Since the vegetable data is synthetic, real-world conclusions should not be drawn from this specific run. However, the model is now econometrically more robust for analyzing real data.*
"""
    
    with open("report.md", "w") as f:
        f.write(report_content)
    
    print("Report generated: report.md")

if __name__ == "__main__":
    generate_report()
