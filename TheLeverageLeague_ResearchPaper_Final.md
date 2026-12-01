# Dividend Policy and Debt Reduction in a Highly Leveraged Firm: Evidence from Steel Authority of India Limited (SAIL) and Indian Steel Peers

**Course:** Corporate Finance: Research Paper  
**Group Name:** The Leverage League  
**Group Members:** Bandaru Jaya Akshitha, Prajna Sharma, Uppu Mokshith Royal  
**Project Track:** Applied Company Analysis (with supporting market evidence from dividend announcements)  

---

## Abstract

Highly leveraged firms face a capital allocation trade off: retaining cash by cutting/ suspending dividends can help reduce debt over time, but investors may interpret payout cuts as signs of financial distress. Using an Applied Company Analysis design, this paper examines whether a leveraged cyclical firm should suspend dividends, reduce them by 50%, or maintain a normal payout. We study Steel Authority of India Limited (SAIL) over FY2017-FY2026 using consolidated financial statements, while reconciling Ind AS 116 lease liabilities. We also construct a year-by-year counterfactual debt model for FY2019-FY2026 with a credit spread stress test, and examine 36 dividend announcements (including 9 cuts) across SAIL, Tata Steel, JSW Steel, and Jindal Steel using verified exchange release timestamps and OLS market model benchmarks.

Two key findings emerge. First, during SAIL's peak-distress year (FY2020, borrowings of ₹54,127 crore), skipping a dividend changes single-year Net Debt/EBITDA by only 0.12x (5.33x under Maintain compared to 5.21x under Suspend). In contrast, the actual deleveraging during FY2021-FY2022 was primarily driven by the recovery in operating cash flows. However, over eight years, dividend suspension reduces FY2026 borrowings by ₹10,815 crore (32.6%) relative to Maintain. Even under a +200 bps credit spread penalty across all debt, the savings remain significant at ₹5,371 crore (16.2%). Second, steel sector dividend cuts show no systematic short window equity penalty, with a seven day CAR of -1.40% on an index adjusted basis. This falls to -0.30% when Jindal Steel's -10.16% outlier is excluded, while SAIL's dividend cuts show a CAR of +1.07%.

Based on these findings, we recommend full dividend suspension during periods of acute financial distress (Net Debt/EBITDA above 4.0x or interest coverage below 2.0x), followed by a 50% partial cut (approximately 14% payout) during moderate recovery.

---

## 1. Introduction

When a capital intensive, highly leveraged firm enters an earnings downturn or faces high debt service obligations, management faces a difficult payout decision. Every rupee distributed as dividends reduces the internal cash available for debt repayment, lowering interest expenses and rebuilding liquidity buffers. At the same time, cutting or suspending dividends can trigger negative stock price reactions if investors interpret the decision as a signal of declining future cash flows. It may also widen borrowing spreads when credit conditions are tight. Evaluating this trade off requires examining both sides together: how much debt can actually be retired through dividend retention over a business cycle, and how equity markets react to dividend cuts within the firm's own industry.

This study asks: Should a highly leveraged firm suspend dividends and redirect cash towards debt reduction, or continue dividends to maintain shareholder confidence? Following the Applied Company Analysis track, supplemented by sector level event study evidence, we examine Steel Authority of India Limited (SAIL) over the ten-year period from FY2017 to FY2026. Although our initial proposal considered Tata Motors, its exposure to Jaguar Land Rover and its 2025 corporate demerger affected multi year financial comparability. SAIL provides a cleaner setting for analysis within a single Indian listed enterprise. It experienced a prolonged high leverage period from FY2017 to FY2020, with net debt to EBITDA above 4.5x and interest coverage below 2.2x, while paying zero or token dividends. This was followed by an operational recovery and regular dividend payouts averaging 28.2% of net profit from FY2021 to FY2026. As a central public sector enterprise (PSU) under government ownership, SAIL also faces practical institutional constraints on maintaining a permanent zero payout policy.

Our analysis combines three empirical steps. First, we compile a reconciled ten-year consolidated financial and ratio dataset for SAIL from Screener.in, explicitly accounting for Ind AS 116 lease liabilities. Second, we develop a year by year counterfactual debt model for FY2019-FY2026 comparing three policies (Maintain at a 28% payout, Cut 50% at 14%, and Suspend at 0%) against SAIL's actual performance, with sensitivity and credit-spread stress tests. Third, since SAIL executed only three dividend cuts during our sample period, we examine short window stock returns around 36 dividend announcements (12 from SAIL and 24 from Tata Steel, JSW Steel, and Jindal Steel), using verified announcement timings and several robustness checks.

The results suggest that neither extreme provides a suitable policy under all conditions. Dividend retention barely moves leverage in a single year of peak distress, but compounds into substantial debt reduction over a full cycle, and Indian steel peers show no systematic short window sell off around dividend cuts. Taken together, the findings support a conditional two regime dividend policy: full dividend suspension during periods of acute financial distress, followed by a 50% partial cut during moderate recovery.

---

## 2. Literature Review

### 2.1 Irrelevance Baseline, Agency Conflicts, and Financial Flexibility

The modern literature on corporate payout policy begins with Miller and Modigliani (1961), who establish that under frictionless market conditions, firm value depends on investment cash flows rather than how earnings are distributed between dividends and retained earnings. However, once market frictions such as agency costs, asymmetric information, taxes and financial distress are introduced, payout policy begins to influence firm value and debt capacity. In highly leveraged firms, dividend decisions become particularly important because they involve a conflict between shareholders and creditors over the allocation of limited internal cash. Empirical evidence suggests that corporate payout decisions reflect this shareholder-creditor conflict and vary with the level of creditor protection (Brockman & Unlu, 2009). Similarly, theoretical work by Kanatas and Qi (2004) demonstrates how debt maturity and dividend commitments interact to limit moral hazard on the part of both managers and lenders.

Target leverage and financial flexibility also influence how firms approach payout decisions. Firms adjust their dividends depending on their position relative to target leverage, with those operating below their target being better positioned to maintain and smooth distributions (Khan, 2021). Financial flexibility also plays an important role in dividend and repurchase decisions, with firms more likely to restrict payouts during periods of limited liquidity and restore them once cash flows stabilise (Kumar & Vergara-Alert, 2020). Dynamic models examining corporate liquidity, debt and default further establish that retaining earnings can increase firm value when external financing is expensive and investment opportunities are valuable (Koussis et al., 2017). However, these models generally operate under assumptions of moderate or low default risk. For cyclical, capital intensive firms carrying substantial debt, these assumptions become less applicable, as retaining cash becomes an important means of deleveraging rather than simply maintaining a financial buffer.

### 2.2 Market Signaling and Credit-Market Costs of Cutting Dividends

Despite the financial benefits of retaining cash, managers are often reluctant to reduce dividends because of the potential market reaction. Survey evidence from Brav et al. (2005) shows that chief financial officers consider maintaining existing dividend levels a major priority, comparable to investment decisions, and generally resort to dividend cuts only under considerable financial pressure. Behavioral finance offers another explanation for this reluctance. Baker et al. (2016) examine dividends as psychological reference points for investors and demonstrate that dividend reductions can trigger disproportionately negative stock market reactions compared to equivalent dividend increases.

The consequences of dividend cuts may also extend beyond equity markets to debt markets. Sun et al. (2021) find that credit default swap (CDS) spreads widen following dividend cuts, particularly during economic downturns and among firms that are already highly leveraged. This suggests that retaining cash through dividend reductions may have an unintended consequence: lenders may perceive the decision as a sign of increased default risk, raising refinancing costs when the firm is already financially constrained. However, evidence on operating performance presents a different perspective. Lie (2005) finds that operating performance generally does not continue to deteriorate following dividend decreases or omissions, beyond a decline in the announcement quarter. This suggests that the initial negative market reaction may sometimes overstate the extent of subsequent operating weakness. Considered together, Lie (2005) and Sun et al. (2021) raise an important question: whether dividend cuts negatively affect leveraged firms through equity market reactions and higher credit spreads, or whether investors recognise measured payout reductions as a necessary form of cash conservation.

### 2.3 Distress Costs of Maintaining Payouts vs. Debt-Overhang Reduction

Maintaining dividend payouts despite weak earnings or excessive leverage can expose firms to significant financial risks. Shiblu and Shohfi (2026) examine loss making firms that continue or increase their total corporate payouts and find that these firms face approximately a 5.9 percentage point higher probability of subsequent financial distress, with little evidence of beneficial signalling. Instead, such payouts are more closely associated with governance frictions than operational strength. Similarly, Andriosopoulos et al. (2021) find that firms making excessive payouts face higher financial distress risk and lower survival rates. Although neither study identifies high leverage as the only factor contributing to distress, both highlight the risks of reducing available cash reserves merely to maintain dividend distributions.

On the other hand, D'Mello et al. (2001) examine firms compelled to reduce dividends following bond covenant violations. Their findings suggest that leveraged managers may delay voluntary dividend cuts to avoid transferring wealth from shareholders to bondholders, thereby postponing balance sheet repair until creditors intervene. Bulan et al. (2007) further distinguish between firms that omit dividends and use the retained cash to reduce debt overhang and recover, and those that continue to underperform even after dividend omissions. Therefore, suspending dividends does not automatically translate into improved financial performance. Its effectiveness depends on whether the retained funds are actually used towards debt reduction and whether the firm's operating cash flows recover.

### 2.4 Partial Cuts vs. Full Suspensions

Earlier event studies have generally examined dividend reductions collectively or focused specifically on complete dividend omissions, with relatively less distinction between partial cuts and full suspensions. Pettenuzzo et al. (2023) make an important contribution by examining these two payout decisions separately within a dynamic econometric framework. Using data on US firms during the COVID-19 shock, they find that highly leveraged firms were considerably more likely to suspend dividends entirely. Their findings also show that full suspensions were associated with large negative abnormal returns, whereas substantial partial cuts were associated with positive abnormal returns. In related research, Pettenuzzo et al. (2021) find that firms suspending dividends experienced faster subsequent stock price recovery.

Together, these findings suggest that equity markets may interpret partial dividend reductions differently from complete suspensions. While a measured reduction can be viewed as a sign of disciplined cash management, a complete suspension may indicate deeper financial difficulties, even if the initial negative stock price reaction subsequently reverses. This distinction provides the basis for examining a 50% partial dividend cut separately from a complete suspension.

### 2.5 Evidence from India and the 2020 Tax Regime Shift

Research on Indian corporate payout decisions highlights both equity-market sensitivity to dividend reductions and the use of debt to finance distributions. However, the relationship between dividend policy and leverage remains relatively less explored. Chatterjee and Tiwari (2022), studying NSE 500 firms over the period 2009-2019, find statistically significant negative abnormal returns around dividend reductions. They also observe that firms reducing dividends often turn to share buybacks to restore investor confidence, with interim dividend cuts generating sharper negative reactions than final dividend cuts. Examining BSE 500 firms, Roy and Maji (2025) find that highly leveraged Indian companies faced difficulties in sustaining payouts during the COVID-19 shock. Mundi and Kumar (2025), meanwhile, document that Indian firms frequently rely on debt to finance discretionary payouts. Collectively, these studies highlight the conflict Indian firms face between maintaining shareholder distributions and managing debt-related financial risks.

An additional consideration when examining Indian dividend decisions after 2020 is the abolition of the Dividend Distribution Tax (DDT) under the Finance Act, 2020, effective FY2021. This reform shifted the tax liability on dividends from companies to shareholders. Agrawal (2021) documents an increase in dividend cuts and omissions around this tax transition, which coincided with the disruptions caused by the pandemic. Consequently, event studies covering this period need to account for announcements made around 2020 so that the effects of the pandemic and changes in dividend taxation are not incorrectly attributed to leverage driven payout decisions.

### 2.6 Research Gap and Positioning of This Study

Existing literature establishes four important aspects of corporate payout policy: (1) dividend decisions reflect shareholder-creditor conflicts and target-leverage constraints; (2) dividend reductions can lead to negative equity market reactions and higher credit spreads, even when operating performance does not deteriorate further; (3) maintaining payouts despite weak earnings can increase financial distress risk; and (4) equity markets distinguish between partial dividend reductions and complete suspensions. However, two important gaps remain.

First, multi-firm studies conducted in the US, such as Pettenuzzo et al. (2023), do not examine how much cumulative debt reduction and improvement in interest coverage an individual leveraged, cyclical firm can achieve over a complete business cycle, or whether these benefits remain significant when borrowing spreads widen. Second, Indian studies (Chatterjee & Tiwari, 2022; Roy & Maji, 2025) examine market reactions to dividend cuts and the effects of pandemic-related disruptions separately, without connecting sector level announcement returns to a firm level counterfactual debt model.

---

## 3. Conceptual Framework and Predictions

Corporate finance theory views dividend policy in a highly leveraged firm as a trade off between retaining internal cash and maintaining positive market signals. Retaining earnings allows firms to reduce net debt, lower future interest expenses, improve interest coverage and reduce the likelihood of covenant breaches or financial distress (Brockman & Unlu, 2009; Shiblu & Shohfi, 2026). This is particularly relevant in cyclical industries such as integrated steel manufacturing, where EBITDA fluctuates significantly with global steel prices while capital expenditure and debt service obligations remain relatively rigid. In such settings, retention can help avoid debt funded dividend payments and reduce debt overhang (Mundi & Kumar, 2025; Bulan et al., 2007).

Retention also carries potential costs. If investors treat past payouts as reference points (Baker et al., 2016), unexpected reductions may be read as negative signals and draw negative abnormal returns. Lenders may likewise read cuts by leveraged firms as higher default risk, widening credit spreads that partially offset the cash saved (Sun et al., 2021). However, the market response depends on the nature and predictability of the reduction, and measured partial cuts in cyclical industries may be interpreted as disciplined cash management rather than severe distress (Pettenuzzo et al., 2023).

Based on these competing mechanisms, we examine three predictions for SAIL and the Indian steel sector:

1. **Prediction 1 (Cumulative vs. Single-Year Balance-Sheet Effect):** Retaining dividends should reduce cumulative debt and interest expenses while improving interest coverage over a multi year period. The extent of debt reduction should depend on the baseline payout ratio and the duration for which dividends are retained. However, during a single year of acute financial distress, the dividend amount is relatively small compared to the total debt of a capital-intensive steelmaker. Therefore, dividend suspension alone is unlikely to resolve a peak-leverage situation without a corresponding recovery in operating cash flows.
2. **Prediction 2 (Equity Market Reaction to Dividend Cuts):** If investors primarily interpret dividend cuts in the steel sector as negative signals about future earnings, short window abnormal returns around these announcements should be significantly negative. However, if measured reductions in a cyclical, capital intensive industry are viewed as a form of expected cash management, consistent with Pettenuzzo et al. (2023), abnormal returns should remain close to zero or be mildly positive.
3. **Prediction 3 (Cut Magnitude, Distress Context, and Borrowing-Spread Resilience):** Partial dividend reductions, particularly those that are predictable following earlier increases in payouts, should result in relatively muted market penalties compared to unexpected cuts. Additionally, the financial benefits of multi year deleveraging should remain substantial even under moderate credit-spread widening, allowing us to examine the credit-market signalling mechanism discussed by Sun et al. (2021). Since SAIL's own dividend cuts occurred during FY2023–FY2025, after its deleveraging phase rather than during the FY2017–FY2020 period of peak distress, we examine this prediction through cross-sectional cut-size analysis and counterfactual credit-spread stress tests, while recognising this timing limitation.

---

## 4. Data and Methodology

### 4.1 Financial Data and Ind AS 116 Debt Reconciliation

Consolidated financial statements for SAIL covering FY2017 through FY2026 (fiscal years ending March 31) were drawn from Screener.in (`S A I L.xlsx`) and checked against SAIL's published annual and quarterly filings. Verification confirms consolidated scope throughout: for instance, FY2026 net profit in the Screener dataset is ₹3,372.80 crore, matching SAIL's consolidated net profit (compared with ₹3,233.5 crore standalone). Operating cash flow (CFO) and investing cash flow (CFI) were taken from the same consolidated cash flow schedule.

An accounting reconciliation was needed for SAIL's total borrowings. SAIL's FY2026 investor presentation emphasizes a non-Ind AS borrowings decline of roughly ₹8,148–₹8,150 crore, from ₹29,811 crore in March 2025 to ₹21,663 crore in March 2026, implying a headline non-Ind AS debt-to-equity ratio of 0.37x. By contrast, Screener's consolidated balance sheet records total Ind AS borrowings of ₹36,933.94 crore in FY2025 and ₹31,927.71 crore in FY2026, closely matching SAIL's reported Ind AS borrowings of ₹31,922 crore (a decline of ₹5,006–₹5,012 crore). Comparing the two series identifies Ind AS adjustments of ₹7,123 crore in FY2025 and ₹10,265 crore in FY2026. SAIL's FY2026 Ind AS 116 notes confirm that capitalized lease liabilities explain this difference, with non-current lease liabilities alone growing from ₹6,553 crore in FY2025 to ₹9,537 crore in FY2026 alongside current lease obligations. We retain total Ind AS borrowings across all ten years (FY2026 D/E = 0.53x, Net Debt/EBITDA = 2.57x) so lease liabilities are consistently included; because our scenario model measures changes in debt relative to actual borrowings, simulated rupee debt savings are invariant to this baseline choice.

Key ratios are defined as follows: $\text{Debt/Equity} = \text{Total Borrowings} / \text{Net Worth}$; $\text{Net Debt/EBITDA} = (\text{Total Borrowings} - \text{Cash \& Bank}) / \text{EBITDA}$; $\text{Interest Coverage} = \text{EBIT} / \text{Interest Expense}$ (where $\text{EBIT} = \text{PBT} + \text{Interest Expense}$, preferred over EBITDA so depreciation in a capital-intensive plant is not ignored); $\text{Payout Ratio} = \text{Dividends Paid} / \text{Net Profit}$; and $\text{Effective Interest Rate}_t = \text{Interest Expense}_t / \left((\text{Borrowings}_t + \text{Borrowings}_{t-1})/2\right)$.

### 4.2 Event-Study Sample, Date Audit, and Verified Release Timing

Because SAIL executed only three dividend cuts over FY2017–FY2026, we expand the announcement sample to 36 events across Indian integrated steelmakers: 12 by SAIL (30 May 2019 to 15 May 2026), 9 by Tata Steel (16 May 2018 to 15 May 2026), 9 by JSW Steel (16 May 2018 to 14 May 2026), and 6 by Jindal Steel (10 March 2022 to 1 May 2026). Daily adjusted closing prices from January 2018 to November 2026 (~2,185 trading days) were downloaded via `yfinance` (`SAIL.NS`, `TATASTEEL.NS`, `JSWSTEEL.NS`, `JINDALSTEL.NS`), along with Nifty Metal (`^CNXMETAL`) and Nifty 50 (`^NSEI`). In `CNXMETAL_2018_present.csv`, 19 index dates contained blank entries even when stocks traded (such as 5 May 2021 and 20 May 2021); returns are calculated over aligned consecutive valid trading days for each stock-index pair so multi-day cumulative returns stay exact.

Each announcement is classified by comparing fiscal-year total split-adjusted dividend per share (adjusting Tata Steel's FY2018–FY2022 payouts for its 10:1 split) against the prior fiscal year: Cut (9 events: 3 SAIL, 2 Tata Steel, 3 JSW Steel, 1 Jindal Steel), Up (15 events), Flat (5 events), Resume/New (5 events where prior-year payout was zero or initial in sample), and n/a (2 events lacking FY2017 baseline data).

Standard dividend feeds such as Yahoo Finance record ex-dividend dates rather than board announcement dates. We audited all 36 announcement dates against BSE/NSE corporate filings and company board outcomes, fixing two peer-file errors (Jindal Steel FY2022 Interim from its 16 March 2022 ex-date to the 10 March 2022 board date, and Tata Steel FY2025 from 28 May 2025 to 12 May 2025) and resolving SAIL's FY2021 final dividend (board approval on 10 June 2021 after close, filed 11 June 2021). We also verified board-meeting conclusion clock times or non-trading-day status for 29 of 36 events, including all 9 cuts and all 12 SAIL announcements. Under Indian exchange hours (NSE/BSE close at 15:30 IST), filings released after 15:30 IST, on weekends (e.g., SAIL 30 January 2021 Saturday → 1 February 2021), or on market holidays (SAIL 20 May 2024 election holiday → 21 May 2024; Jindal Steel 1 May 2026 Maharashtra Day → 4 May 2026) assign Trading Day 0 to the next trading session (Verified Timing). Seven older peer non-cut filings lacked explicit conclusion timestamps in public summaries and remain on the announcement day, with all findings tested under both uniform Timing A (same day) and uniform Timing B (next trading day).

### 4.3 Event-Study and Counterfactual Equations

For stock $i$ and benchmark $m$ (Nifty Metal primary; Nifty 50 secondary check for SAIL), index-adjusted abnormal returns are defined as:

$$AR_{i,t} = R_{i,t} - R_{m,t} \tag{1}$$

where $R_{i,t} = P_{i,t}/P_{i,t-1} - 1$ is the daily adjusted total return. As an econometric check controlling for firm-specific systematic risk, we also estimate an OLS market model over a 120-trading-day pre-event window $t \in [-139, -20]$:

$$AR_{i,t}^{MM} = R_{i,t} - \left(\hat{\alpha}_i + \hat{\beta}_i R_{m,t}\right) \tag{2}$$

Abnormal returns are summed across the two-day announcement window $[0, +1]$ and seven-day event window $[-3, +3]$:

$$CAR_i[t_1, t_2] = \sum_{t=t_1}^{t_2} AR_{i,t}, \qquad \text{Significant if } |CAR_i[t_1, t_2]| > 2\,\sigma_{i,\text{pre}}\sqrt{k} \tag{3}$$

where $k = t_2 - t_1 + 1 \in \{2, 7\}$ and $\sigma_{i,\text{pre}}$ is the pre-event daily residual standard deviation over $[-139, -20]$.

For SAIL's counterfactual scenario model starting in FY2019 (using FY2018 actuals as the base), let $D_t^{s} = \rho \cdot \theta_s \cdot \max(\text{Net Profit}_t, 0)$ denote the dividend paid in year $t$ under policy $s$, where $\rho = 0.28$ is the baseline normal payout ratio (matching SAIL's FY2021–FY2026 actual average of 28.2%) and $\theta_s \in \{1.0, 0.5, 0.0\}$ represents Maintain, Cut 50%, and Suspend. Holding EBITDA, cash balances, and operating cash flows at historical actuals, cumulative extra debt relative to SAIL's actual borrowings evolves according to:

$$\Delta B_t^{s} = \Delta B_{t-1}^{s} + \left(D_t^{s} - D_t^{\text{actual}}\right) + \left(r_t + \delta_s\right)\Delta B_{t-1}^{s}(1 - \tau) + \delta_s B_{t-1}^{\text{actual}}(1 - \tau) \tag{4}$$

where $r_t$ is SAIL's effective interest rate in year $t$, $\tau = 25.17\%$ is the statutory corporate tax shield, and $\delta_s$ is the credit-spread penalty ($\delta_s = 0$ in baseline scenarios; $\delta_s \in \{100, 200\text{ bps}\}$ applied across all prior-year debt under Cut 50% and Suspend in the Sun et al., 2021 stress test). Counterfactual borrowings and net worth are $B_t^{s} = B_t^{\text{actual}} + \Delta B_t^{s}$ and $NW_t^{s} = NW_t^{\text{actual}} - \Delta B_t^{s}$.

---

## 5. Results and Analysis

### 5.1 SAIL's Leverage and Payout History (FY2017–FY2026)

Table 1 and Figure 1 summarize SAIL's ten-year financial trajectory across two distinct operating regimes. During the high-leverage phase (FY2017–FY2020), depressed steel spreads and heavy capital expenditure pushed consolidated borrowings from ₹41,396 crore in FY2017 to a peak of ₹54,127 crore in FY2020. Net Debt/EBITDA stayed elevated at 9.57x (FY2018), 4.58x (FY2019), and 5.23x (FY2020), while EBIT interest coverage remained weak at −0.87x (FY2017), 0.81x (FY2018), 2.12x (FY2019), and 1.95x (FY2020). With negative net profit in FY2017–FY2018 and negative operating cash flow in FY2020 (−₹618 crore), SAIL naturally omitted dividends in three of those four years, paying only a token ₹207 crore (8.8% payout) in FY2019.

| Measure | FY17 | FY18 | FY19 | FY20 | FY21 | FY22 | FY23 | FY24 | FY25 | FY26 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Sales (₹ Cr) | 44,210 | 57,496 | 66,973 | 61,664 | 69,114 | 103,477 | 104,448 | 105,378 | 102,479 | 110,811 |
| EBITDA (₹ Cr) | 115 | 4,708 | 9,807 | 10,264 | 12,776 | 21,363 | 8,038 | 11,149 | 10,690 | 12,119 |
| Net Profit (₹ Cr) | −2,756 | −281 | 2,349 | 2,121 | 4,148 | 12,243 | 2,177 | 3,067 | 2,372 | 3,373 |
| Operating Cash Flow (₹ Cr) | 2,160 | 6,164 | 7,215 | −618 | 23,430 | 30,987 | −5,290 | 2,911 | 9,914 | 19,039 |
| Borrowings (Ind AS, ₹ Cr) | 41,396 | 45,409 | 45,170 | 54,127 | 37,677 | 17,284 | 30,773 | 36,323 | 36,934 | 31,928 |
| Cash & Bank (₹ Cr) | 379 | 346 | 288 | 445 | 796 | 786 | 551 | 673 | 967 | 733 |
| Dividends Paid (₹ Cr) | 0 | 0 | 207 | 0 | 1,157 | 3,614 | 620 | 826 | 661 | 971 |
| Debt / Equity (x) | 1.12 | 1.23 | 1.14 | 1.30 | 0.83 | 0.32 | 0.56 | 0.64 | 0.63 | 0.53 |
| Net Debt / EBITDA (x) | n.m. | 9.57 | 4.58 | 5.23 | 2.89 | 0.77 | 3.76 | 3.20 | 3.36 | 2.57 |
| Interest Coverage (x) | −0.87 | 0.81 | 2.12 | 1.95 | 3.56 | 10.60 | 2.42 | 2.64 | 2.16 | 3.09 |
| Payout Ratio (%) | n.m. | n.m. | 8.8% | 0.0% | 27.9% | 29.5% | 28.5% | 26.9% | 27.9% | 28.8% |

*Table 1. SAIL consolidated financial trajectory, leverage ratios, and dividend payouts, FY2017–FY2026. Source: Screener.in consolidated export (`S A I L.xlsx`) and `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`SAIL Data` sheet). Ex-Ind AS borrowings were ₹29,811 crore (FY25) and ₹21,663 crore (FY26).*

The recovery and regular-payout phase (FY2021–FY2026) followed a strong steel cycle upswing. Operating cash flows surged to ₹23,430 crore in FY2021 and ₹30,987 crore in FY2022, allowing SAIL to cut consolidated debt by more than two-thirds to ₹17,284 crore (0.77x Net Debt/EBITDA; 10.60x interest coverage) while paying ₹1,157 crore and ₹3,614 crore in dividends. From FY2023 to FY2026, higher capital expenditure (CFI moving from −₹3,371 crore in FY2023 to −₹7,899 crore in FY2026) and new lease additions lifted Ind AS borrowings back to ₹30,773–₹36,934 crore before FY2026 operating cash flows (₹19,039 crore) brought Ind AS debt down to ₹31,928 crore (2.57x Net Debt/EBITDA, 3.09x interest coverage). Across FY2021–FY2026, SAIL kept its payout ratio consistently between 26.9% and 29.5% of net profit.

![Figure 1. SAIL Historical Leverage, Operating Coverage, and Dividends Paid (FY2017–FY2026)](figures/Figure1_SAIL_Leverage_Dividends.png)

### 5.2 Event-Study Results and Econometric Robustness (36 Announcements)

Table 2 reports average abnormal returns across all 36 steel-sector dividend announcements under Verified Timing for both index-adjusted and OLS market-model benchmarks. Shifting after-hours announcements to the next trading session resolves the apparent sign distortion seen in unshifted calendar dates. Under Verified Timing, Up announcements (`n = 15`) earn positive average abnormal returns (`+0.56%` on Day 0, `+0.45%` on `[0,+1]`, and `+0.22%` on `[−3,+3]` index-adjusted; `+0.40%` under the market model), Resume/New events (`n = 5`) average `+1.29%` on Day 0 and `+1.09%` over seven days, and Flat events (`n = 5`) stay close to zero (`+0.08%`). Across the 9 dividend cuts, the immediate two-day reaction is essentially zero (`+0.11%` on Day 0 and `0.00%` over `[0,+1]` under both benchmarks), with a modest negative mean over seven days (`−1.40%` index-adjusted; `−1.94%` market model).

| Change Type | Events | IDX AR Day 0 | IDX CAR [0,+1] | IDX CAR [−3,+3] | MM AR Day 0 | MM CAR [0,+1] | MM CAR [−3,+3] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Cut | 9 | +0.11% | 0.00% | −1.40% | +0.09% | 0.00% | −1.94% |
| Up | 15 | +0.56% | +0.45% | +0.22% | +0.42% | +0.27% | +0.40% |
| Flat | 5 | −0.10% | +0.35% | +0.08% | −0.05% | +0.32% | +0.28% |
| Resume/New | 5 | +1.29% | −0.12% | +1.09% | +0.68% | −1.08% | +0.08% |
| n/a | 2 | +0.35% | −0.76% | +0.49% | +0.26% | −0.94% | −0.13% |
| **All Events** | **36** | **+0.45%** | **+0.18%** | **−0.07%** | **+0.30%** | **−0.05%** | **−0.28%** |

*Table 2. Average abnormal returns by dividend-change classification under Verified Timing (Nifty Metal benchmark). Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Event Summary` & `Timing & Robustness`) and `analysis_robustness.py`.*

Disaggregating the 9 cuts in Table 3 and Figure 2 shows that the `−1.40%` seven-day average comes almost entirely from one outlier: Jindal Steel's FY2023 final cut (16 May 2023, DPS reduced from ₹3.00 to ₹2.00, `−33.3%`), which fell `−10.16%` (`t = −2.62`) index-adjusted and `−11.69%` (`t = −3.01`) under the market model. Every other cut in the sample lies well within the normal `±2 SD` noise band (`|t| ≤ 1.31`). Excluding Jindal Steel, the remaining eight cuts average `−0.30%` over seven days. SAIL's own three cuts, namely March 2023 interim (`−0.47%`), May 2023 final (`−1.05%`), and May 2025 final (`+4.73%`), average `+1.07%` index-adjusted (`+0.71%` market model) against Nifty Metal, and `+0.66%` (`+0.58%` market model) against Nifty 50.

| Company | FY & Type | Announced → Day 0 | DPS Change | IDX CAR [0,+1] | IDX CAR [−3,+3] | MM CAR [−3,+3] | MM t-stat (β) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| SAIL | FY23 Interim | 16 Mar → 17 Mar 23 | −82.9% | +1.58% | −0.47% | −0.97% | −0.27 (0.99) |
| SAIL | FY23 Final | 26 May → 26 May 23 | −82.9% | +0.49% | −1.05% | −1.32% | −0.37 (0.88) |
| SAIL | FY25 Final | 28 May → 29 May 25 | −20.0% | +0.66% | +4.73% | +4.42% | +1.19 (1.18) |
| Tata Steel | FY20 Final | 29 Jun → 30 Jun 20 | −23.1% | +0.51% | +2.90% | +2.56% | +0.57 (1.05) |
| Tata Steel | FY23 Final | 02 May → 03 May 23 | −29.4% | +0.45% | +0.22% | +0.33% | +0.10 (0.77) |
| JSW Steel | FY20 Final | 22 May → 26 May 20 | −51.2% | +5.69% | −1.83% | −3.91% | −0.90 (1.15) |
| JSW Steel | FY23 Final | 19 May → 22 May 23 | −80.4% | −4.31% | −4.22% | −3.86% | −1.31 (0.64) |
| JSW Steel | FY25 Final | 23 May → 26 May 25 | −61.6% | +0.06% | −2.72% | −2.99% | −1.18 (0.77) |
| Jindal Steel | FY23 Final | 16 May → 17 May 23 | −33.3% | −5.16% | −10.16% | −11.69% | −3.01 (0.96) |
| **All Cuts Mean** | **n = 9** | **Verified Timing** | **−50.5%** | **0.00%** | **−1.40%** | **−1.94%** | **r = +0.275** |

*Table 3. Event-by-event breakdown of all nine dividend cuts under Verified Timing. Source: `analysis_robustness.py` and `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Timing & Robustness`).*

![Figure 2. Seven-Day Cumulative Abnormal Returns (CAR [−3,+3]) Across All 9 Dividend Cuts](figures/Figure2_EventStudy_Cuts_and_Robustness.png)

Table 4 and Figure 3 confirm that these findings hold across alternative sensitivity specifications. Treating all 9 cuts uniformly under Timing A (`−0.21%`) or Timing B (`−1.22%`) leads to the same conclusion as Verified Timing (`−1.40%`). Dropping the two cuts from May–June 2020 (Tata Steel June 2020 and JSW Steel May 2020, which overlapped with COVID-19 uncertainty and DDT repeal) leaves 7 cuts averaging `−1.95%` index-adjusted (`−2.30%` market model), still driven by Jindal Steel (`−0.58%` across the remaining six). Moreover, percentage cut magnitude correlates weakly and positively with seven-day CAR (`r = +0.275` index-adjusted; `r = +0.223` market model): steep post-windfall normalizations (SAIL FY2023 at `−82.9%` after ₹8.75/share in FY2022; JSW Steel FY2023 at `−80.4%` after ₹17.35/share) saw muted reactions because peak-cycle payouts were viewed as temporary, whereas Jindal Steel's smaller `−33.3%` cut coincided with weak quarterly earnings.

| Robustness Specification | N | IDX CAR [0,+1] | IDX CAR [−3,+3] | MM CAR [0,+1] | MM CAR [−3,+3] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| All Cuts: Verified Timing (vs. Nifty Metal) | 9 | 0.00% | −1.40% | 0.00% | −1.94% |
| All Cuts: Timing A (Same Day) | 9 | +0.33% | −0.21% | — | — |
| All Cuts: Timing B (Next Trading Day) | 9 | +0.09% | −1.22% | — | — |
| Cuts Excluding 2020 COVID/DDT Window | 7 | −0.89% | −1.95% | −0.73% | −2.30% |
| SAIL-Only Cuts (vs. Nifty Metal) | 3 | +0.91% | +1.07% | +0.87% | +0.71% |
| SAIL-Only Cuts (vs. Nifty 50) | 3 | — | +0.66% | — | +0.58% |
| All Non-Cut Events (Up / Flat / Resume / n/a) | 27 | +0.24% | +0.38% | −0.06% | +0.28% |

*Table 4. Event-study robustness across timing conventions, benchmarks, and sub-samples. Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Timing & Robustness` sheet).*

![Figure 3. Event-Study Sub-Sample Robustness & Cut Magnitude vs. Market Reaction](figures/Figure3_EventStudy_By_Type_and_Timing.png)

### 5.3 Counterfactual Scenario Model, Sensitivity, and Credit-Spread Stress Tests

Table 5 and Figure 4 (Panel A) compare eight-year counterfactual debt outcomes for SAIL across FY2019–FY2026. Under Maintain (28% payout), cumulative dividends total ₹8,918 crore and FY2026 borrowings finish at ₹33,156 crore (`D/E 0.56x`, `Net Debt/EBITDA 2.68x`, `Interest Coverage 2.98x`), slightly above SAIL's Actual FY2026 debt of ₹31,928 crore (`₹8,055 crore` actual dividends) because Maintain forces a 28% payout in FY2019–FY2020 when SAIL paid almost nothing. Cutting the payout in half (Cut 50%) frees ₹4,459 crore in cash, saves ₹1,268 crore in pre-tax interest (₹949 crore after the 25.17% tax shield), and reduces FY2026 debt by ₹5,408 crore (16.3%) to ₹27,749 crore (`D/E 0.43x`, `Net Debt/EBITDA 2.23x`, `Interest Coverage 3.44x`). Suspending dividends completely frees ₹8,918 crore in cash, saves ₹2,536 crore in pre-tax interest, and cuts FY2026 borrowings by ₹10,815 crore (32.6%), roughly one-third of Maintain debt, down to ₹22,341 crore (`D/E 0.32x`, `Net Debt/EBITDA 1.78x`, `Interest Coverage 4.06x`).

The peak-distress year (FY2020) highlights an important boundary on what dividend policy alone can accomplish. In FY2020, SAIL carried ₹54,127 crore of borrowings, whereas a 28% dividend on FY2020 net profit (₹2,121 crore) equals just ₹594 crore. As a result, FY2020 Net Debt/EBITDA moves by only 0.12x across policy extremes, from 5.33x (Maintain) to 5.27x (Cut 50%) and 5.21x (Suspend), while interest coverage shifts from 1.93x to 1.96x. Dividend retention is therefore a powerful cumulative deleveraging tool across a full cycle, rather than a stand-alone fix for a single-year leverage spike.

| Measure (FY2019–FY2026, ₹ Crore) | Maintain (28%) | Cut 50% (14%) | Suspend (0%) | Actual (Historical) |
| :--- | :---: | :---: | :---: | :---: |
| Total Dividends Paid (FY19–FY26) | 8,918 | 4,459 | 0 | 8,055 |
| Cash Freed vs. Maintain | 0 | 4,459 | 8,918 | 863 |
| Interest Saved vs. Maintain (Pre-Tax) | 0 | 1,268 | 2,536 | 366 |
| Borrowings, End of FY2026 | 33,156 | 27,749 | 22,341 | 31,928 |
| Debt Lower than Maintain, FY2026 | 0 | 5,408 (16.3%) | 10,815 (32.6%) | 1,229 (3.7%) |
| Debt / Equity, FY2026 | 0.56x | 0.43x | 0.32x | 0.53x |
| Net Debt / EBITDA, FY2026 | 2.68x | 2.23x | 1.78x | 2.57x |
| Interest Coverage, FY2026 | 2.98x | 3.44x | 4.06x | 3.09x |
| Net Debt / EBITDA, FY2020 (Peak Debt) | 5.33x | 5.27x | 5.21x | 5.23x |
| Interest Coverage, FY2020 | 1.93x | 1.94x | 1.96x | 1.95x |

*Table 5. SAIL counterfactual scenario outcomes versus actual historical path, FY2019–FY2026. Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Scenario Summary` sheet).*

Table 6 checks robustness across alternative normal payout rates (20% to 40%), interest-rate shifts (±200 bps on incremental debt), and a Credit-Spread Stress Test motivated by Sun et al. (2021). Varying the baseline payout from 20% to 40% scales FY2026 debt savings from ₹7,725 crore (25.7%) to ₹15,450 crore (40.9%), while FY2020 Net Debt/EBITDA stays confined between 5.21x and 5.39x across all cases. Shifting incremental borrowing rates by ±200 bps moves Suspend savings slightly between ₹10,252 crore (31.0%) and ₹11,409 crore (34.3%).

Panel C of Table 6 and Figure 4 (Panel B) go further by testing what happens if cutting or suspending dividends triggers a borrowing-spread penalty across SAIL's entire prior-year debt stock (not merely marginal debt) for all eight years. Even under a severe +200 bps penalty applied to all prior debt, Suspend still finishes FY2026 at ₹27,786 crore, saving ₹5,371 crore (16.2%) relative to Maintain (₹33,156 crore). Under a +100 bps penalty, Suspend still saves ₹8,175 crore (24.7%), and Cut 50% saves ₹2,621 crore (₹30,535 crore vs. ₹33,156 crore). Only under a permanent +200 bps spread penalty applied to the entire debt stock does Cut 50% (₹33,490 crore) lose its cumulative advantage over Maintain.

| Sensitivity / Stress Specification | Maintain FY26 | Cut 50% FY26 | Suspend FY26 | Suspend Saved vs. Maintain |
| :--- | :---: | :---: | :---: | :---: |
| **A. Normal Payout Ratio** | | | | |
| Low Payout (20%) | 30,066 | 26,204 | 22,341 | 7,725 (25.7%) |
| Base Payout (28%) | 33,156 | 27,749 | 22,341 | 10,815 (32.6%) |
| High Payout (40%) | 37,792 | 30,066 | 22,341 | 15,450 (40.9%) |
| **B. Effective Rate Shift (Incremental Debt)** | | | | |
| Rate −200 bps | 33,040 | 27,914 | 22,789 | 10,252 (31.0%) |
| Rate +200 bps | 33,283 | 27,578 | 21,874 | 11,409 (34.3%) |
| **C. Credit-Spread Stress Test (All Prior Debt)** | | | | |
| +100 bps Penalty on Cut 50% / Suspend | 33,156 | 30,535 | 24,981 | 8,175 (24.7%) |
| +200 bps Penalty on Cut 50% / Suspend | 33,156 | 33,490 | 27,786 | 5,371 (16.2%) |

*Table 6. Sensitivity of FY2026 borrowings (₹ crore) to payout ratio, incremental interest rates, and total-debt credit-spread penalties. Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Sensitivity` sheet).*

![Figure 4. SAIL Counterfactual Borrowings Paths (FY2018–FY2026) & Credit-Spread Stress Test](figures/Figure4_Scenario_Borrowings_and_StressTest.png)

---

## 6. Discussion, Limitations, and Final Recommendation

### 6.1 Corporate-Finance Interpretation and Institutional Context

Bringing the counterfactual simulations together with the steel-sector event study resolves the central tension framed in Section 3. Consistent with Prediction 1, dividend policy works primarily as a medium-term compounding mechanism rather than an immediate crisis remedy. In FY2020, SAIL carried ₹54,127 crore of debt against ₹594 crore of counterfactual normal dividends, so skipping one year's distribution barely changed leverage multiples (`5.21x` vs. `5.33x` Net Debt/EBITDA). Real balance-sheet repair in FY2021–FY2022 came from ₹54,417 crore in combined operating cash flows. Over an eight year cycle, however, abstaining from a 28% payout builds ₹8,918 crore of retained cash plus ₹2,536 crore in pre tax interest savings, lowering FY2026 debt by almost a third and supporting the cash-retention view of Bulan et al. (2007) and Kumar and Vergara-Alert (2020).

Consistent with Prediction 2 and Pettenuzzo et al. (2023), Indian steel stocks did not suffer a broad short window penalty on partial dividend cuts (`CAR [0,+1] = 0.00%`; `CAR [−3,+3] = −1.40%`, or `−0.30%` without Jindal Steel's outlier). Equity investors in cyclical commodity producers appear to expect dividends to flex with steel margins, particularly after peak windfalls such as SAIL's ₹8.75/share in FY2022 and JSW Steel's ₹17.35/share in FY2022. In addition, the credit spread stress test addressing Prediction 3 shows that even if cutting dividends widened borrowing spreads across all debt by +100 to +200 bps (the Sun et al., 2021 channel), full dividend suspension still leaves SAIL far less leveraged than maintaining payouts.

Institutional ownership also shapes what is realistic in practice. As a government-controlled central public sector enterprise (CPSE), SAIL does not set payout policy in a purely private shareholder-creditor setting: sovereign dividend expectations create pressure to distribute profits once earnings recover. That governance context explains why SAIL halted or minimized payouts during its FY2017–FY2020 distress years, yet quickly settled back into a ~28% payout band once profitability returned in FY2021–FY2026.

### 6.2 Limitations

Seven limitations qualify our empirical findings:
1. **Small Cut Sample (`n = 9` cuts; `3` for SAIL):** Event study means are descriptive rather than formal causal proof, with only Jindal Steel May 2023 crossing the 2-SD significance threshold.
2. **SAIL's Cuts Occurred Post-Deleveraging:** During SAIL's acute distress (FY2017–FY2020), dividends were already nil or token; its three cuts happened in FY2023-FY2025 when D/E was moderate (`0.56x–0.64x`), so we cannot observe a SAIL cut under acute distress directly.
3. **Partial Cuts Only:** All nine sector cuts were partial reductions (`-20%` to `-83%`) in profitable years rather than full `0%` omissions; complete suspensions could carry stronger negative signals (Pettenuzzo et al., 2023).
4. **Confounding Earnings and Macro/Tax Releases:** Most final dividends are announced alongside annual financial results, and two 2020 cuts coincided with COVID-19 and DDT abolition (addressed via our ex-2020 sensitivity check).
5. **Seven Older Peer Non-Cut Timestamps:** While 29 of 36 events (including all 9 cuts and all 12 SAIL announcements) have verified clock times or non trading day shifts, seven older peer non cut filings lacked explicit conclusion timestamps and are bounded via Timing A vs. Timing B sensitivity.
6. **Static Partial-Equilibrium Counterfactual:** The debt model holds EBITDA, CapEx, and cash balances fixed at historical actuals and excludes formal covenant triggers or credit-rating downgrades (partially addressed via the credit-spread stress test).
7. **Ind AS 116 Debt Convention and PSU Constraints:** Consolidated borrowings include capitalized lease liabilities (`₹7,123-₹10,265 crore` above ex-Ind AS debt), though counterfactual debt changes are invariant to this baseline, and SAIL's CPSE status limits permanent zero dividend policies.

### 6.3 Actionable Recommendation

Taken together, the balance sheet simulations and event study results favor a conditional two regime dividend policy over any rigid rule:
- **Regime 1: Acute Financial Distress (`Net Debt/EBITDA > 4.0x` or `EBIT Interest Coverage < 2.0x`, as in SAIL FY2017–FY2020)** Suspend dividends (0% payout). Conserving cash outweighs signaling risks, prevents debt financed payouts (Mundi & Kumar, 2025), reduces the financial distress exposure documented by Shiblu and Shohfi (2026), and compounds into substantial debt reduction when paired with operating cash flow and working capital discipline.
- **Regime 2: Moderate Leverage / Cyclical Recovery (`Net Debt/EBITDA 2.0x-3.5x`, as in SAIL FY2023-FY2026)** Adopt a 50% partial cut (~14% flexible payout). A 50% partial cut captures half of the cumulative deleveraging benefit (saving ₹5,408 crore and raising FY2026 interest coverage from `2.98x` to `3.44x`), avoids full-suspension signaling risk (Pettenuzzo et al., 2023), fits the muted equity-market response to partial steel sector cuts, and satisfies CPSE stakeholder expectations while protecting CapEx headroom.

---

## 7. Conclusion

Returning to our opening question, whether a highly leveraged firm should suspend dividends to retire debt or maintain payouts to preserve investor confidence depends on time horizon and leverage regime. Applied to SAIL over FY2017-FY2026, skipping a single year's dividend cannot fix an acute distress spike on its own (`5.21x` vs. `5.33x` Net Debt/EBITDA in FY2020), where operating cash flows determine recovery. Over an eight-year horizon, however, dividend suspension reduces FY2026 borrowings by nearly one-third (₹10,815 crore), and a 50% cut delivers half of that gain (₹5,408 crore), with material debt savings surviving even a +200 bps credit-spread penalty across all debt. At the same time, verified-timing event evidence across 36 Indian steel announcements shows no systematic equity penalty for partial dividend cuts (`CAR [0,+1] = 0.00%`; `CAR [-3,+3] = -1.40%`, or `-0.30%` excluding one outlier). A regime-contingent rule that suspends dividends during acute distress and shifts to a calibrated 50% partial cut during moderate recovery offers leveraged cyclical firms the strongest balance between balance sheet resilience and shareholder confidence. Future work could examine multi sector Indian CPSEs alongside explicit debt-covenant schedules and post 2020 payout smoothing regressions.

---

## References

Agrawal, A. (2021). Impact of elimination of dividend distribution tax on Indian corporate firms amid COVID disruptions. *Journal of Risk and Financial Management*, *14*(9), 413.

Andriosopoulos, D., De Cesari, A., & Stathopoulos, K. (2021). Excess corporate payouts and financial distress risk. *European Financial Management*, *27*(5), 865–898.

Baker, M., Mendel, B., & Wurgler, J. (2016). Dividends as reference points: A behavioral signaling approach. *Review of Financial Studies*, *29*(3), 697–738.

Brav, A., Graham, J. R., Harvey, C. R., & Michaely, R. (2005). Payout policy in the 21st century. *Journal of Financial Economics*, *77*(3), 483–527.

Brockman, P., & Unlu, E. (2009). Dividend policy, creditor rights, and the agency costs of debt. *Journal of Financial Economics*, *92*(2), 276–299.

Bulan, L., Subramanian, N., & Tanlu, L. (2007). *When are dividend omissions good news?* [Working paper]. Brandeis University.

Chatterjee, C., & Tiwari, S. (2022). Dividend reduction and stock price reaction in Indian market: Is there a role of share repurchase? *Journal of Indian Business Research*, *14*(4), 447–471.

D'Mello, R., Mukherjee, T., & Tawatnuntachai, O. (2001). Forced versus voluntary dividend reduction: An agency cost explanation. *Financial Review*, *36*(1), 1–22.

Kanatas, G., & Qi, J. (2004). Dividends and debt with managerial agency and lender holdup. *Management Science*, *50*(9), 1249–1260.

Khan, S. A. (2021). Leverage target and payout policy. *Journal of Financial Research*, *44*(1), 53–79.

Koussis, N., Martzoukos, S. H., & Trigeorgis, L. (2017). Corporate liquidity and dividend policy under uncertainty. *Journal of Banking & Finance*, *81*, 221–235.

Kumar, P., & Vergara-Alert, C. (2020). The effect of financial flexibility on payout policy. *Journal of Financial and Quantitative Analysis*, *55*(1), 263–289.

Lie, E. (2005). Operating performance following dividend decreases and omissions. *Journal of Corporate Finance*, *12*(1), 27–53.

Miller, M. H., & Modigliani, F. (1961). Dividend policy, growth, and the valuation of shares. *Journal of Business*, *34*(4), 411–433.

Mundi, H. S., & Kumar, D. (2025). Financing discretionary payout via debt or equity: Evidence from India. *Macroeconomics and Finance in Emerging Market Economies*, *18*(1), 101–119.

Pettenuzzo, D., Sabbatucci, R., & Timmermann, A. (2021). *Outlasting the pandemic: Corporate payout and financing decisions during Covid-19* (CEPR Discussion Paper No. 16145). Centre for Economic Policy Research.

Pettenuzzo, D., Sabbatucci, R., & Timmermann, A. (2023). Dividend suspensions and cash flows during the Covid-19 pandemic: A dynamic econometric model. *Journal of Econometrics*, *235*(2), 1522–1541.

Roy, P., & Maji, S. G. (2025). Dividend policy and COVID-19 pandemic: An empirical study of Indian firms. *Global Business and Economics Review*, *33*(1), 1–23.

Shiblu, K. A., & Shohfi, T. (2026). Costly signals: Corporate payouts amidst losses and financial distress. *Journal of Banking & Finance*. https://doi.org/10.1016/j.jbankfin.2026.107814

Sun, C., Wang, S., & Zhang, C. (2021). Corporate payout policy and credit risk: Evidence from credit default swap markets. *Management Science*, *67*(9), 5755–5775.

---

## Appendix A: Artificial Intelligence Use Disclosure

In accordance with Section 5.2 of the Corporate Finance Course Project Guidelines, the group discloses all material uses of AI tools during this project:

| AI Tool | What It Was Used For | How Output Was Independently Verified |
| :--- | :--- | :--- |
| **Claude (Anthropic)** | Project ideation, candidate firm selection criteria, and guideline coverage checks and we used it to make tables nicer in the research paper. | Checked every section and requirement ourselves against the course guidelines PDF and verified all cited papers manually. |
| **ChatGPT (OpenAI)** | Initial company screening comparisons, ratio-formula checks (EBIT vs. EBITDA coverage), and preliminary Excel checklists. | Verified all ratio definitions against course material and reconciled Screener.in consolidated accounting lines directly from `S A I L.xlsx`. |
| **Gemini (Google)** | Writing and fixing Python code to extract stock prices and dividend data from Yahoo Finance (`yfinance`), drafting early event-study and debt-scenario scripts, and checking why Screener debt differed from SAIL's presentation. | Checked the downloaded CSV files ourselves, fixed wrong peer announcement dates and adjusted-price mismatches directly using BSE/NSE filings, and matched SAIL's debt numbers using its Ind AS 116 lease disclosures. |
| **Other (AI tools)** | All underlying numbers and initial charts were created by us in Excel; AI was used separately to smooth the chart styling, fix labels, and combine related charts into clean multi-panel figures. | Checked every plotted number, percentage, axis scale, and label on all four figures directly against our Excel sheets. |

---

## Appendix B: Division of Work and Supporting Files Guide

### B.1 Team Member Contributions (The Leverage League)

| Member | Primary Contributions |
| :--- | :--- |
| **Bandaru Jaya Akshitha** | Sourced and reconciled SAIL's consolidated FY2017–FY2026 financial statements (`S A I L.xlsx`), verified Ind AS 116 lease liability adjustments, computed historical leverage/coverage ratios, and contributed to literature synthesis. |
| **Uppu Mokshith Royal** | Collected historical dividend announcements and daily adjusted stock/index prices (`yfinance` CSVs), audited all 36 BSE/NSE announcement dates and release timestamps, executed the event study and robustness checks (`analysis_robustness.py`), and coordinated final deliverables. |
| **Prajna Sharma** | Designed and built the dynamic FY2019–FY2026 counterfactual scenario model (*Maintain*, *Cut 50%*, *Suspend*), conducted payout, interest-rate, and credit-spread sensitivity analyses, and coordinated literature integration and final paper editing. |

### B.2 Mapping of Tables and Figures to Supporting Files

- **Table 1 & Figure 1:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`SAIL Data` sheet) and `S A I L.xlsx` (`Data Sheet`).
- **Tables 2–4 & Figures 2–3:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Events`, `Event Summary`, `Timing & Robustness`, `Date Verification` sheets) and `analysis_robustness.py` (reading the six raw CSVs in `corp fin PROJECT/`).
- **Tables 5–6 & Figure 4:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Scenarios`, `Scenario Summary`, `Sensitivity` sheets).
