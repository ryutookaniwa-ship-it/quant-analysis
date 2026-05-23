# Vegetable Price vs Restaurant Stock Price Analysis Report (Refined)

## Executive Summary
This report analyzes the correlation between the **monthly returns** of Cabbage prices and the **monthly returns** of major Italian restaurant chains: **Saizeriya (7581.T)** and **Skylark (3197.T)**.

The analysis tests the hypothesis that **vegetable price fluctuations have a delayed impact on stock returns**, specifically looking at a **1-month lag**.

> [!NOTE]
> Vegetable price data is synthetic (generated based on seasonal trends) for demonstration purposes. Stock data is real (from Yahoo Finance).

## Methodology (Refined)

To address potential autocorrelation and spurious regression issues in the initial analysis, the following improvements were made:

1.  **Stationarity (Returns)**: 
    -   Converted both Stock Prices and Vegetable Prices to **Monthly Returns** (Percentage Change) to make the time series stationary.
    -   Formula: `(Price_t - Price_{t-1}) / Price_{t-1}`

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
Analysis Results: Vegetable Price Returns vs Stock Returns (Refined)
==================================================================
Methodology:
1. Converted prices to monthly returns (pct_change).
2. Lagged Vegetable Returns by 1 month.
3. Standardized Vegetable Returns (Z-score).
==================================================================

Stock: 7581.T
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                 7581.T   R-squared:                       0.018
Model:                            OLS   Adj. R-squared:                  0.001
Method:                 Least Squares   F-statistic:                     1.058
Date:                Fri, 20 Feb 2026   Prob (F-statistic):              0.308
Time:                        16:11:11   Log-Likelihood:                 77.189
No. Observations:                  59   AIC:                            -150.4
Df Residuals:                      57   BIC:                            -146.2
Df Model:                           1                                         
Covariance Type:            nonrobust                                         
=======================================================================================
                          coef    std err          t      P>|t|      [0.025      0.975]
---------------------------------------------------------------------------------------
const                   0.0204      0.009      2.353      0.022       0.003       0.038
Cabbage_Return_Lag1    -0.0090      0.009     -1.029      0.308      -0.026       0.009
==============================================================================
Omnibus:                        0.280   Durbin-Watson:                   1.749
Prob(Omnibus):                  0.869   Jarque-Bera (JB):                0.441
Skew:                          -0.131   Prob(JB):                        0.802
Kurtosis:                       2.667   Cond. No.                         1.01
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.

---------------------------------------------------------

Stock: 3197.T
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                 3197.T   R-squared:                       0.004
Model:                            OLS   Adj. R-squared:                 -0.013
Method:                 Least Squares   F-statistic:                    0.2431
Date:                Fri, 20 Feb 2026   Prob (F-statistic):              0.624
Time:                        16:11:12   Log-Likelihood:                 96.561
No. Observations:                  59   AIC:                            -189.1
Df Residuals:                      57   BIC:                            -185.0
Df Model:                           1                                         
Covariance Type:            nonrobust                                         
=======================================================================================
                          coef    std err          t      P>|t|      [0.025      0.975]
---------------------------------------------------------------------------------------
const                   0.0136      0.006      2.187      0.033       0.001       0.026
Cabbage_Return_Lag1     0.0031      0.006      0.493      0.624      -0.009       0.016
==============================================================================
Omnibus:                        8.252   Durbin-Watson:                   2.097
Prob(Omnibus):                  0.016   Jarque-Bera (JB):                7.508
Skew:                           0.794   Prob(JB):                       0.0234
Kurtosis:                       3.731   Cond. No.                         1.01
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.

---------------------------------------------------------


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
