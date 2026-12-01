# The Leverage League — Corporate Finance Final Project Package

**Title:** Dividend Policy and Debt Reduction in a Highly Leveraged Firm: Evidence from Steel Authority of India Limited (SAIL) and Indian Steel Peers  
**Group Members:** Bandaru Jaya Akshitha, Prajna Sharma, Uppu Mokshith Royal  
**Track:** Applied Company Analysis (with market evidence from dividend announcements)  

## Deliverables Overview
1. `Group_LEVERAGE_LEAGUE_ResearchPaper_Final.pdf` — Final research paper (27 pages; APA 7th citations, embedded figures, equations, tables, and appendices; Markdown source in `TheLeverageLeague_ResearchPaper_Final.md`).
2. `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` — Master financial model and event-study workbook (all 1,332 Excel formulas intact across 11 tabs).
3. `Group_LEVERAGE_LEAGUE_AnalysisCode_Final.zip` — Supporting scripts, raw datasets, and documentation:
   - `analysis_robustness.py` — Reproduces the 36-event study under Verified Timing, Timing A/B, OLS Market-Model (`[-139, -20]`), SAIL-only (Nifty Metal & Nifty 50), Ex-2020 COVID/DDT sensitivity, and 9-cut magnitude correlation (`r = +0.275`).
   - `figures/` — Publication-ready charts (`Figure1`–`Figure4`).
   - `corp fin PROJECT/` — Raw Screener.in export (`S A I L.xlsx`), daily adjusted price CSVs (`SAIL`, `TATASTEEL`, `JSWSTEEL`, `JINDALSTEL`, `CNXMETAL`, `NSEI`, 2018–2026), dividend histories, exploratory notebooks (`all.ipynb`, `dividends_all.ipynb`), and intermediate audit workbooks.

## How to Run the Verification & Robustness Script
Requirements: Python 3.10+ with `openpyxl` installed.
```bash
python analysis_robustness.py
```
The script reads the price CSVs inside `corp fin PROJECT/` and the event table in the master `.xlsx` workbook, outputting all event-study tables and robustness checks to standard output.
