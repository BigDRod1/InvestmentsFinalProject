# MFIM 640 – Final Project

Risk and return analysis of 5 stocks and 5 ETFs using monthly data from **Jan 2017 to Sep 2026** (117 months), plus the CRSP market and risk-free rate from Kenneth French's data library.

## Deliverables (what to open first)

| Deliverable required by the instructions | File |
|---|---|
| Written report (answers, 2 tables, 2 diagrams) | `MFIM 640 - Final Report.pdf` (Word version: `MFIM 640 - Final Report1.docx`) |
| Presentation slides | `Final Project.pptx` |
| Data (csv / xlsx) | `problems2_3.xlsx` (main spreadsheet), plus the CSVs in `data/` |
| Python code | `main.ipynb` (Jupyter notebook) |

## Assets analyzed

| Stocks | ETFs |
|---|---|
| AAPL – Apple | TLT – Long-term Treasury bonds |
| KO – Coca-Cola | GLD – Gold |
| NVDA – Nvidia | USO – Oil |
| TSLA – Tesla | VNQ – Real estate (REITs) |
| WMT – Walmart | SPY – S&P 500 |

The stocks were picked to cover a wide range of betas, from low (KO, WMT) to high (NVDA, TSLA).

## Where each problem is answered

| Problem | What it asks | Where to look |
|---|---|---|
| 1 | Monthly returns, then annualized avg return, volatility and Sharpe ratio | `problems2_3.xlsx`, **Data** sheet (returns) and **Annualized Performance** sheet (table) |
| 2 | Equal-weighted portfolio P | `problems2_3.xlsx`: column **P**, next to the asset returns, and its row in the Annualized Performance table |
| 3 | Diagram of avg return vs. volatility | The return vs. volatility diagram in the report, and slide 7 |
| 4 | Can P be efficient? What else is needed? How to build the efficient frontier | `main.ipynb`, sections **4i, 4ii and 4iii**. We also plotted the frontier as an extra. |
| 5 | CAPM regressions (alpha, beta, t-stats, R²), mispricing, beta of P = average beta | `main.ipynb`, **Problem 5** and sections **5i to 5iii**. The table is in the report. |
| 6 | SML diagram, are the assets consistent with the CAPM? | `main.ipynb`, **Problem 6** and sections **6i and 6ii**. The SML diagram is in the report and on slide 12. |
| 7 | Tactical tilt for P | `main.ipynb`, **Recommendation** cells at the end. Also slides 13 to 16. |

**Main findings:** every asset has a non-zero alpha, so none sit exactly on the SML. **TLT and VNQ** fall below the SML (negative alpha), so they look **overpriced**. Our tilt drops those two and builds an efficient portfolio from the rest, targeting the market's volatility. We built two versions: one that allows short sales and one that is long-only.

## Folder contents

```
main.ipynb               Python code for downloading the data and solving Problems 4-7
problems2_3.xlsx / .csv  Monthly returns and annualized table (Problems 1-3)
data/
  monthly_prices.csv       Month-end prices, Dec 2016 - Sep 2026 (Yahoo Finance)
  monthly_returns.csv      Monthly returns of the 10 assets
  problem2_returns.csv     Returns + portfolio P + market (Mkt) + risk-free (RF)
  F-F_Research_Data_Factors*.csv   Kenneth French market and risk-free data
charts/                  Images used in the slides (efficient frontier, alpha and beta ranges)
requirements.txt         Python packages needed
```

## Running the code (optional)

```bash
pip install -r requirements.txt
jupyter notebook main.ipynb
```

Run the cells from top to bottom. The first cell downloads the prices from Yahoo Finance.
