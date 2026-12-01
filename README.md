# Dividend Policy and Debt Reduction in a Highly Leveraged Firm: Evidence from SAIL and Indian Steel Peers

**Group:** The Leverage League (`Bandaru Jaya Akshitha`, `Prajna Sharma`, `Uppu Mokshith Royal`)  
**Course Track:** Corporate Finance (AY 2026–2027) — Applied Company Analysis with Supporting Market Event-Study Evidence  

---

## About

This project investigates a core corporate-finance capital-allocation trade-off:

> **Should a highly leveraged firm suspend dividends and redirect cash toward debt reduction, or continue dividends to maintain shareholder confidence?**

We evaluate **Steel Authority of India Limited (SAIL)** over **FY2017–FY2026**—spanning both an acute high-leverage regime (FY2017–FY2020, zero/token dividends) and a post-recovery regular-payout phase (FY2021–FY2026, ~28.2% average payout)—paired with market-reaction evidence across **36 dividend announcements (including 9 cuts)** from SAIL and three listed Indian steel peers (**Tata Steel, JSW Steel, Jindal Steel**).

### Core Analytical Pillars
1. **Consolidated Accounting Reconciliation:** Full ten-year SAIL financial & leverage history reconciling headline non-Ind AS borrowings (`₹29,811 Cr` FY25 → `₹21,663 Cr` FY26) against Ind AS consolidated borrowings (`₹36,934 Cr` → `₹31,928 Cr`) via Ind AS 116 lease liabilities (`₹7,123 Cr`–`₹10,265 Cr`).
2. **Dynamic Counterfactual Debt Model (FY2019–FY2026):** Simulates *Maintain (28%)*, *Cut 50% (14%)*, and *Suspend (0%)* policies against SAIL's actual historical path across payout sensitivities (`20%–40%`), incremental rate shifts (`±200 bps`), and an 8-year **credit-spread stress test** (`+100 / +200 bps` across *all* prior debt, motivated by Sun et al., 2021).
3. **Audited Multi-Peer Event Study:** Re-verifies all 36 BSE/NSE board announcement dates, applies verified post-close (`15:30 IST`) / holiday / weekend release timing for 29/36 filings (including all 9 cuts and all 12 SAIL events), and tests index-adjusted and OLS market-model (`[-139, -20]`) CARs against Nifty Metal and Nifty 50, plus an ex-2020 COVID/DDT sensitivity check.

---

## Key Findings

### 1. Time Horizon Separates Acute Distress from Multi-Year Deleveraging (FY2019–FY2026)

| Measure (₹ Crore) | Maintain (28%) | Cut 50% (14%) | Suspend (0%) | Actual (Historical) |
|---|---:|---:|---:|---:|
| Total Dividends Paid (FY19–FY26) | 8,918 | 4,459 | 0 | 8,055 |
| Cash Freed vs. Maintain | 0 | 4,459 | 8,918 | 863 |
| Interest Saved vs. Maintain (Pre-Tax) | 0 | 1,268 | 2,536 | 366 |
| **Borrowings, End of FY2026** | **33,156** | **27,749** | **22,341** | **31,928** |
| **Debt Reduction vs. Maintain (FY26)** | **0** | **5,408 (16.3%)** | **10,815 (32.6%)** | **1,229 (3.7%)** |
| Debt / Equity (FY2026) | 0.56x | 0.43x | 0.32x | 0.53x |
| Net Debt / EBITDA (FY2026) | 2.68x | 2.23x | 1.78x | 2.57x |
| Interest Coverage (FY2026) | 2.98x | 3.44x | 4.06x | 3.09x |
| Net Debt / EBITDA (FY2020 Peak Debt) | 5.33x | 5.27x | 5.21x | 5.23x |

- **Single-Year Crisis Limit:** In SAIL's peak-distress year (FY2020, borrowings `₹54,127 Cr`), skipping a normal dividend (`₹594 Cr`) shifts Net Debt/EBITDA by just `0.12x` (`5.33x → 5.21x`). Actual FY2021–FY2022 deleveraging was driven by surging operating cash flows (`₹23,430 Cr` and `₹30,987 Cr`).
- **Compounding Multi-Year Power:** Over eight years, full suspension cuts FY2026 debt by **₹10,815 Cr (32.6%)**—and still saves **₹5,371 Cr (16.2%)** even under a harsh **+200 bps** borrowing-spread penalty applied to *all* prior debt.

### 2. No Systematic Equity Penalty for Steel-Sector Partial Cuts
- **All 9 Cuts (Verified Timing vs. Nifty Metal):** `CAR [0,+1] = 0.00%`, `CAR [-3,+3] = -1.40%` index-adjusted (`-1.94%` market model).
- **Driven by One Outlier:** Excluding Jindal Steel's May 2023 cut (`-10.16%`, *t* = `-2.62`; `-11.69%` MM), the remaining 8 cuts average **-0.30%**, all inside the normal `±2 SD` noise band.
- **SAIL's 3 Cuts:** Average **+1.07%** CAR `[-3,+3]` index-adjusted (`+0.71%` MM) vs. Nifty Metal, and **+0.66%** (`+0.58%` MM) vs. Nifty 50.
- **Cut Size vs. Reaction (`r = +0.275`):** Larger post-windfall payout normalizations (e.g., `-82.9%` at SAIL, `-80.4%` at JSW Steel) did not trigger steeper drops.

### 3. Policy Recommendation: Conditional Two-Regime Rule
- **Regime 1 — Acute Distress** (`Net Debt/EBITDA > 4.0x` or `EBIT Interest Coverage < 2.0x`): **Suspend dividends (0%)** to conserve cash and avoid debt-financed payouts.
- **Regime 2 — Moderate Leverage / Recovery** (`Net Debt/EBITDA 2.0x–3.5x`): Adopt a **50% partial cut (~14% payout)** to capture half of multi-year deleveraging gains while maintaining investor and public-sector stakeholder confidence.

---

## Visual Overview

### Historical Leverage, Interest Coverage & Payout Regimes (FY2017–FY2026)
![SAIL Historical Leverage, Coverage, and Dividends](figures/Figure1_SAIL_Leverage_Dividends.png)

### Event-Study Reactions Across All 9 Dividend Cuts
![Seven-Day CAR Across 9 Dividend Cuts](figures/Figure2_EventStudy_Cuts_and_Robustness.png)

### Sub-Sample Robustness & Cut-Magnitude Relationship
![Event-Study Sub-Sample Robustness & Scatter](figures/Figure3_EventStudy_By_Type_and_Timing.png)

### Counterfactual Debt Paths & Credit-Spread Stress Test
![SAIL Counterfactual Borrowings & Credit-Spread Stress Test](figures/Figure4_Scenario_Borrowings_and_StressTest.png)

---

## Repository Structure

```text
├── Group_LEVERAGE_LEAGUE_ResearchPaper_Final.pdf    # Final 27-page research paper (APA 7th, appendices)
├── TheLeverageLeague_ResearchPaper_Final.md         # Markdown source of the research paper
├── Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx  # 11-tab Excel model (1,332 verified formulas)
├── analysis_robustness.py                           # Reproducible Python event-study & robustness audit
├── figures/                                         # Publication-ready PNG charts (Figure1–Figure4)
└── corp fin PROJECT/                                # Raw Screener export, 6 yfinance CSVs, event logs & notebooks
    ├── S A I L.xlsx
    ├── SAIL_2018_present.csv / TATASTEEL / JSWSTEEL / JINDALSTEL / CNXMETAL / NSEI
    ├── SAIL_Dividend_Events_Study_Master.csv
    ├── all.ipynb
    ├── analysis/
    └── divident announcements/
```

---

## How to Reproduce the Event Study & Robustness Checks

Requirements: Python 3.10+ with `openpyxl` (plus standard data libraries such as `numpy` and `pandas` in Anaconda/Python).

```bash
python analysis_robustness.py
```

The script reads the raw price CSVs inside `corp fin PROJECT/` and the audited event table in `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx`, printing all Verified Timing, Timing A/B, OLS Market-Model (`[-139, -20]`), Ex-2020 COVID/DDT sensitivity, SAIL-only (Nifty Metal & Nifty 50), and cut-magnitude correlation results.
