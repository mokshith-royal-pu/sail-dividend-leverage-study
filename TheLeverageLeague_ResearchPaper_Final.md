# Dividend Policy and Debt Reduction in a Highly Leveraged Firm: Evidence from Steel Authority of India Limited (SAIL) and Indian Steel Peers

**Course:** Corporate Finance (Academic Year 2026–2027)  
**Group Name:** The Leverage League  
**Group Members:** Bandaru Jaya Akshitha, Prajna Sharma, Uppu Mokshith Royal  
**Project Track:** Applied Company Analysis (with supporting market evidence from dividend announcements)  

---

## Abstract

Highly leveraged firms face a recurring capital-allocation conflict: retaining cash by cutting or suspending dividends accelerates deleveraging, yet investors may interpret payout reductions as adverse signals of financial weakness. Using an Applied Company Analysis design, this study evaluates whether a leveraged cyclical firm should suspend dividends, cut them by 50%, or maintain a normal payout. We examine Steel Authority of India Limited (SAIL) over FY2017–FY2026 using consolidated financial statements (reconciling Ind AS 116 lease liabilities), build a year-by-year counterfactual debt model for FY2019–FY2026 with a credit-spread stress test, and analyze 36 dividend announcements (including 9 cuts) across SAIL and three listed Indian steel peers—Tata Steel, JSW Steel, and Jindal Steel—using verified exchange release timestamps and OLS market-model benchmarks. Two central results emerge. First, in SAIL's peak-distress year (FY2020, borrowings ₹54,127 crore), dividend policy barely alters single-year leverage (Net Debt/EBITDA of 5.33x under Maintain versus 5.21x under Suspend), whereas operating cash-flow recovery drove actual FY2021–FY2022 deleveraging. Over an eight-year horizon, however, suspending dividends lowers FY2026 borrowings by ₹10,815 crore (32.6%) relative to a 28% Maintain payout—and still reduces FY2026 debt by ₹5,371 crore (16.2%) even under a +200 bps credit-spread penalty across all debt. Second, steel-sector dividend cuts show no broad short-window equity penalty (seven-day CAR of −1.40% index-adjusted; −0.3% excluding one −10.16% Jindal Steel outlier; +1.07% across SAIL's cuts). We recommend full dividend suspension during acute distress (Net Debt/EBITDA above 4.0x or interest coverage below 2.0x) and a 50% partial cut (~14% payout) during moderate recovery to capture meaningful debt reduction while preserving investor and public-sector stakeholder confidence.

*(Word count: 249 words)*

---

## 1. Introduction

When a capital-intensive, highly leveraged corporation enters an earnings downturn or faces elevated debt service, managers confront an acute payout dilemma. Every rupee distributed to equity holders reduces the internal cash available to pay down debt, lower interest expense, and rebuild balance-sheet buffers. Conversely, cutting or omitting dividends risks triggering adverse equity market reactions if investors read the cut as a signal of deteriorating cash flows, and may raise borrowing spreads when credit markets are tight. Navigating this trade-off requires quantifying both sides of the ledger: how much deleveraging dividend retention actually achieves over time, and how severely equity markets penalize dividend reductions in the firm's own sector.

This paper investigates the research question: **Should a highly leveraged firm suspend dividends and redirect cash toward debt reduction, or continue dividends to maintain shareholder confidence?** Following the **Applied Company Analysis** track—supplemented by sector-level market event-study evidence—we center our evaluation on Steel Authority of India Limited (SAIL) over the ten-year period from FY2017 to FY2026. Although our preliminary proposal initially considered Tata Motors, Tata Motors' concurrent exposure to its UK subsidiary (Jaguar Land Rover) and its 2025 corporate demerger disrupted multi-year financial comparability. SAIL provides a far cleaner natural setting within a single Indian listed enterprise: it experienced a prolonged high-leverage regime from FY2017 through FY2020—with net debt-to-EBITDA exceeding 4.5x and interest coverage below 2.2x while paying zero or token dividends—followed by an operational recovery and regular dividend phase from FY2021 through FY2026, during which payouts averaged 28.2% of net profit. Crucially, SAIL is also a central public-sector enterprise (PSU) under government control, introducing realistic institutional constraints on complete payout elimination.

To bridge firm-level balance-sheet mechanics with market-signaling evidence, our study integrates three empirical pillars. First, we assemble a reconciled ten-year consolidated financial and ratio history for SAIL from Screener.in (`S A I L.xlsx`), explicitly resolving a ₹7,123 crore (FY2025) to ₹10,265 crore (FY2026) gap between SAIL's non-Ind AS borrowings and its Ind AS consolidated borrowings driven by Ind AS 116 lease liabilities. Second, we construct a dynamic, year-by-year counterfactual scenario model for FY2019–FY2026 comparing three distinct policies—**Maintain** (28% normal payout), **Cut 50%** (14% payout), and **Suspend** (0% payout)—against SAIL's **Actual** historical path, testing robustness across alternative payout rates (20%–40%), interest-rate shifts (±200 bps), and a credit-spread stress test (+100 bps and +200 bps across all debt) reflecting credit-market penalties. Third, because SAIL itself executed only three dividend cuts over the sample period, we evaluate short-window equity market reactions across 36 dividend announcements (12 SAIL events and 24 events from Tata Steel, JSW Steel, and Jindal Steel), verifying all 36 announcement dates against exchange disclosures, applying verified market-close release timing, and cross-checking results with OLS market-model benchmarks, SAIL-only tests against Nifty 50, an ex-2020 COVID/tax-window check, and cut-magnitude correlation tests.

Our findings challenge simplistic prescriptions at both extremes. In an acute single-year peak-leverage crisis such as SAIL's FY2020 (borrowings of ₹54,127 crore), retaining one year of normal dividends (~₹594 crore) moves Net Debt/EBITDA by just 0.12x (from 5.33x to 5.21x); actual deleveraging in FY2021–FY2022 was driven overwhelmingly by surging operating cash flows (₹23,430 crore and ₹30,987 crore), not dividend restraint alone. Over a multi-year cycle, however, compounding dividend retention and after-tax interest savings reduce FY2026 borrowings by ₹10,815 crore (32.6%) under Suspend and by ₹5,408 crore (16.3%) under Cut 50%, with substantial debt savings surviving even a harsh +200 bps borrowing-spread penalty. Meanwhile, Indian steel peers suffered virtually no average short-window sell-off around partial dividend cuts once verified release timing is applied (0.00% CAR `[0,+1]` and −1.40% CAR `[−3,+3]` across 9 cuts; +1.07% across SAIL's own cuts), with negative averages driven by a single statistically significant outlier (Jindal Steel May 2023 at −10.16%). Taken together, the evidence supports a conditional decision rule: full suspension during acute financial distress, transitioning to a calibrated 50% partial cut during moderate-leverage recovery.

---

## 2. Literature Review

### 2.1 Irrelevance Baseline, Agency Conflicts, and Financial Flexibility

The modern analysis of corporate payout policy begins with the irrelevance theorem of Miller and Modigliani (1961), which shows that in frictionless capital markets, a firm's value depends strictly on its investment cash flows rather than how earnings are split between dividends and retained earnings. Once real-world frictions—such as agency conflicts, asymmetric information, taxes, and distress costs—are introduced, however, payout policy directly affects both firm value and financing capacity. In highly leveraged firms, dividend policy sits at the center of a conflict between shareholders and creditors over limited internal cash. Empirical evidence demonstrates that payout decisions reflect this shareholder–creditor tension and vary systematically with creditor protection (Brockman & Unlu, 2009), while theoretical models show how debt structure and dividend commitments interact to mitigate moral hazard by both managers and lenders (Kanatas & Qi, 2004).

Capital structure targets and financial flexibility further shape payout choices. Firms adjust dividends according to their position relative to target leverage, with below-target firms better able to sustain and smooth payouts (Khan, 2021). Similarly, financial flexibility is a primary determinant of dividend and repurchase policy, implying that firms may curtail payouts during tight liquidity regimes to preserve balance-sheet headroom and restore distributions once cash flows recover (Kumar & Vergara-Alert, 2020). Dynamic models of corporate liquidity, debt, and default also confirm that retaining earnings can enhance firm value when external financing is costly and investment opportunities are valuable, though those models typically assume moderate or low default risk (Koussis et al., 2017). For capital-intensive cyclical firms carrying heavy debt loads, those benign conditions often break down, turning dividend retention into an urgent deleveraging question rather than a routine liquidity buffer.

### 2.2 Market Signaling and Credit-Market Costs of Cutting Dividends

If retaining cash reduces leverage, managers still resist cutting dividends because equity markets penalize payout reductions. Survey evidence from Brav et al. (2005) establishes that financial executives treat maintaining the existing dividend level as a first-order priority, nearly on par with investment decisions, and cut dividends only under severe pressure. Behavioral theory attributes this asymmetric response to investor reference points: Baker et al. (2016) model dividends as psychological benchmarks, showing that dividend cuts trigger disproportionately negative price reactions compared with equivalent dividend increases.

Importantly, the costs of cutting dividends are not confined to equity markets. Sun et al. (2021) find that credit default swap (CDS) spreads widen significantly following dividend cuts, especially during economic downturns and among already stressed borrowers. This raises the possibility that a dividend cut intended to conserve cash could simultaneously increase debt-refinancing spreads when a leveraged firm can least afford higher borrowing costs. Yet evidence on real fundamentals points in a more nuanced direction: Lie (2005) documents that operating performance generally does not continue to deteriorate after dividend decreases or omissions beyond a dip in the announcement quarter, suggesting that initial market pessimism often overstates post-cut operational decline. Contrasting Lie (2005) with Sun et al. (2021) highlights a critical empirical tension—whether cutting dividends harms a leveraged firm through negative equity and credit-spread signals, or whether markets treat measured cuts as prudent cash conservation.

### 2.3 Distress Costs of Maintaining Payouts vs. Debt-Overhang Reduction

Continuing to pay dividends despite weak earnings or excessive debt carries substantial downside risk. Shiblu and Shohfi (2026) examine loss-making firms that maintain or increase total corporate payouts and find roughly a 5.9 percentage point higher probability of subsequent financial distress alongside little evidence of beneficial signaling; instead, such payouts reflect governance frictions rather than operational strength. Similarly, Andriosopoulos et al. (2021) show that firms making excessive payouts face elevated financial distress risk and significantly lower survival rates. While neither study isolates high financial leverage as the sole mechanism, both underscore the danger of draining cash reserves to defend a dividend signal.

At the same time, D'Mello et al. (2001) study firms forced to cut dividends after bond covenant violations and show that highly leveraged firms may delay voluntary cuts precisely to avoid transferring wealth from shareholders to bondholders—delaying balance-sheet repair until creditors force action. Crucially, Bulan et al. (2007) distinguish between dividend omitters that use retained cash to reduce debt overhang and restore performance versus those that continue to underperform even after suspending payouts. Their findings suggest that stopping dividends is not automatically beneficial on its own; rather, the outcome depends on whether retained cash is systematically directed toward debt reduction and whether operating cash flows support recovery.

### 2.4 Partial Cuts vs. Full Suspensions

Most classical dividend studies either pool all reductions together or focus solely on complete omissions. A key contribution by Pettenuzzo et al. (2023) is separating partial dividend cuts from complete suspensions within a dynamic econometric framework. Studying US firms during the COVID-19 shock, they show that highly leveraged firms were disproportionately likely to suspend dividends entirely, and that full suspensions were met with large negative abnormal returns, whereas large partial cuts were actually associated with positive abnormal returns. In complementary work, Pettenuzzo et al. (2021) further document that firms suspending dividends experienced faster subsequent stock price recovery. Together, these findings suggest that equity investors distinguish between a calibrated partial reduction—interpreted as disciplined financial management—and a total suspension, which signals deeper distress, even if short-term price drops later mean-revert. This distinction motivates evaluating a 50% partial cut separately from a full dividend suspension.

### 2.5 Evidence from India and the 2020 Tax Regime Shift

Evidence on Indian corporate payouts underscores both market sensitivity and debt-financed payout behavior, though leverage-specific trade-offs remain less explored. Chatterjee and Tiwari (2022) analyze NSE 500 firms over 2009–2019 and document statistically significant negative abnormal returns around dividend reduction announcements, with affected firms frequently turning to share repurchases to rebuild investor confidence; notably, they also find that interim dividend cuts trigger sharper negative reactions than final dividend cuts. Focusing on BSE 500 firms, Roy and Maji (2025) show that highly leveraged Indian firms struggled to maintain payouts during the COVID-19 shock, while Mundi and Kumar (2025) report that Indian firms frequently rely on debt to finance discretionary payouts. Collectively, these studies indicate that Indian firms face real tension between sustaining shareholder distributions and managing debt vulnerability.

Evaluating Indian payout decisions after 2020 also requires accounting for the abolition of the Dividend Distribution Tax (DDT) under the Finance Act, 2020 (effective FY2021), which shifted dividend taxation from corporations to individual shareholders. Agrawal (2021) documents a rise in dividend terminations and reductions around this regime shift, though the reform coincided directly with COVID-19 economic disruptions. Consequently, any event study of Indian firms covering 2020 must treat announcements in that window cautiously to avoid conflating leverage-driven dividend cuts with pandemic and tax-transition shocks.

### 2.6 Research Gap and Positioning of This Study

Taken together, existing literature establishes four core insights: (1) payouts reflect shareholder–creditor agency conflicts and target-leverage constraints; (2) cutting dividends risks adverse equity and credit-spread reactions, though operating fundamentals need not worsen; (3) maintaining payouts amid financial weakness raises distress and survival risks; and (4) equity markets appear to differentiate partial cuts from full suspensions. However, two practical gaps remain for corporate decision-making in emerging markets. First, prior multi-firm US studies (e.g., Pettenuzzo et al., 2023) do not quantify how much cumulative debt and interest coverage an individual leveraged cyclical firm actually saves over a multi-year cycle under alternative payout rules, nor whether those balance-sheet gains survive higher borrowing spreads. Second, Indian event studies (Chatterjee & Tiwari, 2022; Roy & Maji, 2025) establish broad market penalties and pandemic pressures without pairing sector-level announcement reactions against a firm-level counterfactual debt model.

This study addresses these gaps through a focused Applied Company Analysis of SAIL over FY2017–FY2026 paired with supporting market evidence from 36 dividend announcements across SAIL and three listed Indian steel peers (Tata Steel, JSW Steel, and Jindal Steel). Rather than attempting an econometric panel regression across all Indian firms or claiming causal identification of the 2020 DDT reform, our design links theory directly to an actionable corporate decision: we simulate year-by-year counterfactual debt paths under Maintain (28%), Cut 50%, and Suspend (0%) policies (including a credit-spread stress test inspired by Sun et al., 2021) and evaluate short-window equity reactions around steel-sector partial cuts under verified release timing, market-model benchmarks, and an ex-2020 COVID/DDT sensitivity check.

---

## 3. Conceptual Framework and Predictions

Corporate finance theory frames payout policy in a highly leveraged firm as a dynamic optimization problem balancing internal cash preservation against external market signaling. Under agency and financial-flexibility models (Brockman & Unlu, 2009; Kumar & Vergara-Alert, 2020), retained cash lowers net debt, reduces interest obligations via compounding interest savings, improves interest coverage, and lowers the probability of financial distress or forced covenant interventions (Andriosopoulos et al., 2021; Shiblu & Shohfi, 2026). In a cyclical industry such as integrated steel manufacturing—where EBITDA swings sharply with global commodity prices while capital expenditure and fixed debt service remain sticky—preserving liquidity during downturns prevents debt-funded payouts (Mundi & Kumar, 2025) and avoids debt overhang (Bulan et al., 2007).

Against these balance-sheet benefits sit two market frictions. First, under behavioral reference-point and signaling models (Baker et al., 2016; Brav et al., 2005), equity investors treat historical dividend levels as anchors; unexpected cuts can convey negative private information about future cash flows, triggering negative abnormal returns. Second, under credit-market signaling (Sun et al., 2021), dividend cuts by leveraged firms may signal rising default risk to bondholders and lenders, widening borrowing spreads and partially eroding the cash saved from withholding payouts. However, Pettenuzzo et al. (2023) suggest that the severity of the market penalty depends on the *form* and *predictability* of the cut: partial dividend reductions made by leveraged firms in cyclical downturns are more likely to be viewed as prudent financial discipline than surprise omissions.

From this framework, we derive three testable predictions for SAIL and the Indian steel sector:

1. **Prediction 1 (Cumulative vs. Single-Year Balance-Sheet Effect):** Retaining dividends lowers cumulative debt and interest expense and improves interest coverage over a multi-year horizon, with total debt reduction scaling with the baseline payout ratio and duration of retention. However, because annual dividends are small relative to total debt in capital-intensive steel producers, dividend suspension alone cannot cure an acute single-year leverage spike during peak distress without an accompanying recovery in operating cash flows.
2. **Prediction 2 (Equity Market Reaction to Dividend Cuts):** If investors interpret steel-sector dividend cuts primarily as negative private news about earnings prospects, abnormal returns around cut announcements will be significantly negative. Conversely, if investors view measured cuts in a cyclical, capital-intensive industry as anticipated cash management or prudent debt protection (consistent with Pettenuzzo et al., 2023), short-window abnormal returns will be near zero or mildly positive.
3. **Prediction 3 (Cut Magnitude, Distress Context, and Borrowing-Spread Resilience):** Within the cross-section of cuts, partial reductions—particularly predictable cuts or cuts following prior payout spikes—should elicit muted penalties compared with unexpected cuts, and multi-year deleveraging gains from dividend retention should remain material even if cutting triggers modest credit-spread widening (testing the Sun et al., 2021 channel). Because SAIL's own dividend cuts occurred in FY2023–FY2025 after deleveraging rather than during its FY2017–FY2020 distress peak, we evaluate Prediction 3 through cross-sectional cut-magnitude analysis and counterfactual credit-spread stress tests while explicitly documenting the leverage-timing limitation.

---

## 4. Data and Methodology

### 4.1 Financial Data and Ind AS 116 Debt Reconciliation

Company-level financial statements for SAIL spanning **FY2017 to FY2026** (fiscal years ending March 31) were obtained from the Screener.in consolidated Excel export (`S A I L.xlsx`) and cross-checked against SAIL's published annual and quarterly financial results. Verification confirms that the series is consolidated: for example, FY2026 net profit in the Screener dataset is **₹3,372.80 crore**, matching SAIL's consolidated net profit (compared with ₹3,233.5 crore standalone). Operating cash flow (`CFO`) and investing cash flow (`CFI`) were extracted from the same consolidated cash-flow schedule.

A critical accounting reconciliation was required for SAIL's borrowings. SAIL's FY2026 results presentation highlights a non-Ind AS borrowings decline of roughly ₹8,148–₹8,150 crore—from **₹29,811 crore** in March 2025 to **₹21,663 crore** in March 2026—implying a headline non-Ind AS debt-to-equity ratio of **0.37x** in FY2026. By contrast, Screener's consolidated balance sheet records total Ind AS borrowings of **₹36,933.94 crore** in FY2025 and **₹31,927.71 crore** in FY2026 (closely matching SAIL's own Ind AS borrowings figure of ₹31,922 crore, a fall of ₹5,006–₹5,012 crore). Subtracting the two series reveals exact Ind AS adjustments of **₹7,123 crore** in FY2025 and **₹10,265 crore** in FY2026. Inspection of SAIL's FY2026 Ind AS 116 disclosures confirms that capitalized lease liabilities explain this gap, with non-current lease liabilities alone rising from ₹6,553 crore in FY2025 to **₹9,537 crore** in FY2026 alongside current lease liabilities. We retain total Ind AS borrowings consistently across all ten years (`FY2026 D/E = 0.53x`, `Net Debt/EBITDA = 2.57x`) so lease obligations are never omitted; importantly, because our counterfactual scenario model computes *changes* in debt relative to actual borrowings, the simulated rupee debt savings are completely invariant to this baseline convention.

Key corporate-finance ratios are defined as follows: $\text{Debt/Equity} = \text{Total Borrowings} / \text{Net Worth}$; $\text{Net Debt/EBITDA} = (\text{Total Borrowings} - \text{Cash \& Bank}) / \text{EBITDA}$; $\text{Interest Coverage} = \text{EBIT} / \text{Interest Expense}$ (where $\text{EBIT} = \text{PBT} + \text{Interest Expense}$, preferred over EBITDA to preserve depreciation charges in a capital-intensive steel business); $\text{Payout Ratio} = \text{Dividends Paid} / \text{Net Profit}$; and $\text{Effective Interest Rate}_t = \text{Interest Expense}_t / \overline{\text{Borrowings}}_{t,t-1}$.

### 4.2 Event-Study Sample, Date Audit, and Verified Release Timing

Because SAIL executed only three dividend cuts between FY2017 and FY2026, we expand the market-reaction sample to **36 dividend announcements** across Indian integrated steel producers: **12 by SAIL** (30 May 2019 to 15 May 2026), **9 by Tata Steel** (16 May 2018 to 15 May 2026), **9 by JSW Steel** (16 May 2018 to 14 May 2026), and **6 by Jindal Steel** (10 March 2022 to 1 May 2026). Daily adjusted closing prices from January 2018 to November 2026 (~2,185 trading days) were retrieved via `yfinance` (`SAIL.NS`, `TATASTEEL.NS`, `JSWSTEEL.NS`, `JINDALSTEL.NS`), alongside benchmark series for **Nifty Metal** (`^CNXMETAL`) and **Nifty 50** (`^NSEI`). In `CNXMETAL_2018_present.csv`, 19 index dates contained blank observations even though constituent equities traded (e.g., 5 May 2021 and 20 May 2021); returns are computed over aligned consecutive valid trading days for each stock–benchmark pair so cumulative multi-day returns remain exact.

Each event is classified by comparing the fiscal-year total split-adjusted dividend per share (e.g., adjusting Tata Steel's FY2018–FY2022 dividends for its 10:1 split) against the prior fiscal year's total: **Cut** (9 events: 3 SAIL, 2 Tata Steel, 3 JSW Steel, 1 Jindal Steel), **Up** (15 events), **Flat** (5 events), **Resume/New** (5 events where prior-year dividend was zero or initial in sample), and **n/a** (2 events lacking FY2017 baseline data).

Crucially, Yahoo Finance dividend feeds report *ex-dividend* dates rather than board announcement dates. We therefore audited all 36 announcement dates against BSE/NSE corporate filings and company outcome intimations, correcting two raw peer-file errors—**Jindal Steel FY2022 Interim** from the 16 March 2022 ex-date to the **10 March 2022** board date, and **Tata Steel FY2025** from 28 May 2025 to **12 May 2025**—and resolving SAIL's FY2021 final dividend (board approval 10 June 2021 after close, listed 11 June 2021). We further verified exact board-meeting clock times or non-trading-day status for **29 of 36 announcements**, including **all 9 cuts** and **all 12 SAIL events**. Following standard Indian market microstructure (NSE/BSE close at 15:30 IST), announcements concluded after 15:30 IST, on weekends (e.g., SAIL 30 January 2021 Saturday → 1 February 2021), or on exchange holidays (SAIL 20 May 2024 election holiday → 21 May 2024; Jindal Steel 1 May 2026 Maharashtra Day → 4 May 2026) shift **Trading Day 0** to the next valid trading session (**Verified Timing**). Seven older peer non-cut filings lacked explicit conclusion timestamps in public summaries and are retained on the announcement day, with all results cross-checked under both uniform **Timing A** (announcement day) and uniform **Timing B** (next trading day).

### 4.3 Event-Study and Counterfactual Equations

For stock $i$ and benchmark $m$ (Nifty Metal primary; Nifty 50 secondary check for SAIL), we first evaluate index-adjusted abnormal returns:

$$AR_{i,t} = R_{i,t} - R_{m,t} \tag{1}$$

where $R_{i,t} = P_{i,t}/P_{i,t-1} - 1$ is the daily adjusted total return. As an econometric robustness check controlling for firm-specific systematic risk, we also estimate an OLS market model over a 120-trading-day pre-event estimation window $t \in [-139, -20]$:

$$AR_{i,t}^{MM} = R_{i,t} - \left(\hat{\alpha}_i + \hat{\beta}_i R_{m,t}\right) \tag{2}$$

Abnormal returns are cumulated over the two-day announcement window $[0, +1]$ and seven-day event window $[-3, +3]$:

$$CAR_i[t_1, t_2] = \sum_{t=t_1}^{t_2} AR_{i,t}, \qquad \text{Significant if } |CAR_i[t_1, t_2]| > 2\,\sigma_{i,\text{pre}}\sqrt{k} \tag{3}$$

where $k = t_2 - t_1 + 1 \in \{2, 7\}$ and $\sigma_{i,\text{pre}}$ is the pre-event daily residual standard deviation over $[-139, -20]$.

For SAIL's counterfactual scenario model starting in FY2019 (FY2018 actuals as base), let $D_t^{s} = \rho \cdot \theta_s \cdot \max(\text{Net Profit}_t, 0)$ denote the dividend paid in year $t$ under policy $s$, where $\rho = 0.28$ is the baseline normal payout ratio (close to SAIL's FY2021–FY2026 actual average of 28.2%) and $\theta_s \in \{1.0, 0.5, 0.0\}$ corresponds to *Maintain*, *Cut 50%*, and *Suspend*. Holding EBITDA, cash balances, and operating cash flows at historical actuals, cumulative extra debt relative to SAIL's actual borrowings evolves as:

$$\Delta B_t^{s} = \Delta B_{t-1}^{s} + \left(D_t^{s} - D_t^{\text{actual}}\right) + \left(r_t + \delta_s\right)\Delta B_{t-1}^{s}(1 - \tau) + \delta_s B_{t-1}^{\text{actual}}(1 - \tau) \tag{4}$$

where $r_t$ is SAIL's effective interest rate in year $t$, $\tau = 25.17\%$ is the statutory corporate tax shield, and $\delta_s$ is the credit-spread penalty parameter ($\delta_s = 0$ in base scenarios; $\delta_s \in \{100, 200\text{ bps}\}$ applied across *all* prior-year borrowings under *Cut 50%* and *Suspend* in the Sun et al., 2021 credit-spread stress test). Counterfactual borrowings and net worth are $B_t^{s} = B_t^{\text{actual}} + \Delta B_t^{s}$ and $NW_t^{s} = NW_t^{\text{actual}} - \Delta B_t^{s}$.

---

## 5. Results and Analysis

### 5.1 SAIL's Leverage and Payout History (FY2017–FY2026)

Table 1 and Figure 1 summarize SAIL's ten-year financial trajectory across two sharply contrasting regimes. During the **high-leverage phase (FY2017–FY2020)**, weak steel margins and heavy capital outlays pushed consolidated borrowings from ₹41,396 crore in FY2017 to a peak of **₹54,127 crore** in FY2020. Net Debt/EBITDA stayed elevated at **9.57x** (FY2018), **4.58x** (FY2019), and **5.23x** (FY2020), while EBIT-based interest coverage remained fragile at **−0.87x** (FY2017), **0.81x** (FY2018), **2.12x** (FY2019), and **1.95x** (FY2020). Faced with negative net profit in FY2017–FY2018 and negative operating cash flow in FY2020 (−₹618 crore), SAIL naturally suspended dividends in three of those four years, paying only a token ₹207 crore (8.8% payout) in FY2019.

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

The **recovery and payout phase (FY2021–FY2026)** began with a dramatic steel up-cycle. Operating cash flows jumped to **₹23,430 crore** in FY2021 and **₹30,987 crore** in FY2022, allowing SAIL to slash borrowings by more than two-thirds—to ₹17,284 crore (`0.77x` Net Debt/EBITDA; `10.60x` interest coverage)—while simultaneously paying ₹1,157 crore and ₹3,614 crore in dividends. From FY2023 to FY2026, higher capital expenditure (`CFI` rising from −₹3,371 crore in FY2023 to −₹7,899 crore in FY2026) and new lease commitments lifted Ind AS borrowings back to ₹30,773–₹36,934 crore before FY2026 operating cash flows (₹19,039 crore) brought Ind AS debt down to **₹31,928 crore** (`2.57x` Net Debt/EBITDA, `3.09x` interest coverage). Throughout FY2021–FY2026, SAIL maintained a remarkably stable payout band between **26.9% and 29.5%** of net profit.

![Figure 1. SAIL Historical Leverage, Operating Coverage, and Dividends Paid (FY2017–FY2026)](figures/Figure1_SAIL_Leverage_Dividends.png)

### 5.2 Event-Study Results and Econometric Robustness (36 Announcements)

Table 2 presents average abnormal returns across all 36 steel-sector dividend announcements using **Verified Timing** under both index-adjusted and OLS market-model specifications. Two clear patterns emerge. First, correcting after-hours announcements to the next trading day resolves the apparent anomaly in unshifted data: under Verified Timing, **Up** announcements (`n = 15`) show positive average abnormal returns (`+0.56%` on Day 0, `+0.45%` on `[0,+1]`, `+0.22%` on `[−3,+3]` index-adjusted; `+0.40%` under the market model), **Resume/New** announcements (`n = 5`) average `+1.29%` on Day 0 and `+1.09%` over seven days, and **Flat** announcements (`n = 5`) hover near zero (`+0.08%`). Second, across the **9 dividend cuts**, the average short-window reaction is virtually zero on announcement (`+0.11%` on Day 0 and `0.00%` over `[0,+1]` under both benchmarks) and modestly negative over seven days (`−1.40%` index-adjusted; `−1.94%` market model).

| Change Type | Events | IDX AR Day 0 | IDX CAR [0,+1] | IDX CAR [−3,+3] | MM AR Day 0 | MM CAR [0,+1] | MM CAR [−3,+3] |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cut** | 9 | +0.11% | 0.00% | −1.40% | +0.09% | 0.00% | −1.94% |
| **Up** | 15 | +0.56% | +0.45% | +0.22% | +0.42% | +0.27% | +0.40% |
| **Flat** | 5 | −0.10% | +0.35% | +0.08% | −0.05% | +0.32% | +0.28% |
| **Resume/New** | 5 | +1.29% | −0.12% | +1.09% | +0.68% | −1.08% | +0.08% |
| **n/a** | 2 | +0.35% | −0.76% | +0.49% | +0.26% | −0.94% | −0.13% |
| **All Events** | **36** | **+0.45%** | **+0.18%** | **−0.07%** | **+0.30%** | **−0.05%** | **−0.28%** |

*Table 2. Average abnormal returns by dividend-change classification under Verified Timing (Nifty Metal benchmark). Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Event Summary` & `Timing & Robustness`) and `analysis_robustness.py`.*

Disaggregating the 9 cuts in Table 3 and Figure 2 demonstrates that the −1.40% seven-day average is driven almost entirely by a single outlier: **Jindal Steel's FY2023 final cut** (16 May 2023, DPS reduced from ₹3.00 to ₹2.00, −33.3%), which posted **−10.16%** (`t = −2.62`) index-adjusted and **−11.69%** (`t = −3.01`) under the market model. Every other cut in the sample falls comfortably inside the normal `±2 SD` noise band (`|t| ≤ 1.31`). Excluding Jindal Steel, the remaining eight cuts average just **−0.30%** over seven days. Crucially, **SAIL's own three cuts**—March 2023 interim (−0.47%), May 2023 final (−1.05%), and May 2025 final (+4.73%)—average **+1.07%** index-adjusted (`+0.71%` market model) against Nifty Metal, and **+0.66%** (`+0.58%` market model) against Nifty 50.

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
| **Jindal Steel** | **FY23 Final** | **16 May → 17 May 23** | **−33.3%** | **−5.16%** | **−10.16%** | **−11.69%** | **−3.01 (0.96)** |
| **All Cuts Mean** | **n = 9** | **Verified Timing** | **−50.5%** | **0.00%** | **−1.40%** | **−1.94%** | **Pearson r = +0.275** |

*Table 3. Event-by-event breakdown of all nine dividend cuts under Verified Timing. Source: `analysis_robustness.py` and `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Timing & Robustness`).*

![Figure 2. Seven-Day Cumulative Abnormal Returns (CAR [−3,+3]) Across All 9 Dividend Cuts](figures/Figure2_EventStudy_Cuts_and_Robustness.png)

Table 4 and Figure 3 confirm that these conclusions hold across every sensitivity specification:
- **Timing Sensitivity:** Treating all 9 cuts uniformly under Timing A (`−0.21%`) or Timing B (`−1.22%`) yields the same qualitative picture as Verified Timing (`−1.40%`).
- **Ex-2020 COVID/DDT Window:** Excluding the two cuts in May–June 2020 (Tata Steel June 2020 and JSW Steel May 2020, which coincided with pandemic uncertainty and DDT abolition) leaves 7 cuts averaging **−1.95%** index-adjusted (**−2.30%** market model)—still reflecting Jindal Steel's outlier (`−0.58%` across the other six).
- **Cut Magnitude Cross-Section:** As shown in Figure 3 (Panel B), percentage cut size is weakly *positively* correlated with 7-day CAR (`r = +0.275` index-adjusted; `r = +0.223` market model): steep normalized reductions following post-COVID windfalls (SAIL FY2023 at −82.9% after ₹8.75/sh in FY2022; JSW Steel FY2023 at −80.4% after ₹17.35/sh) produced near-zero or modest reactions because markets viewed peak-cycle payouts as temporary, whereas Jindal Steel's smaller −33.3% cut occurred alongside disappointing quarterly results.

| Robustness Specification | N | IDX CAR [0,+1] | IDX CAR [−3,+3] | MM CAR [0,+1] | MM CAR [−3,+3] |
| :--- | :---: | :---: | :---: | :---: | :---: |
| All Cuts — Verified Timing (vs. Nifty Metal) | 9 | 0.00% | −1.40% | 0.00% | −1.94% |
| All Cuts — Timing A (Same Day) | 9 | +0.33% | −0.21% | — | — |
| All Cuts — Timing B (Next Trading Day) | 9 | +0.09% | −1.22% | — | — |
| Cuts Excluding 2020 COVID/DDT Window | 7 | −0.89% | −1.95% | −0.73% | −2.30% |
| SAIL-Only Cuts (vs. Nifty Metal) | 3 | +0.91% | +1.07% | +0.87% | +0.71% |
| SAIL-Only Cuts (vs. Nifty 50) | 3 | — | +0.66% | — | +0.58% |
| All Non-Cut Events (Up / Flat / Resume / n/a) | 27 | +0.24% | +0.38% | −0.06% | +0.28% |

*Table 4. Event-study robustness across timing conventions, benchmarks, and sub-samples. Source: `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Timing & Robustness` sheet).*

![Figure 3. Event-Study Sub-Sample Robustness & Cut Magnitude vs. Market Reaction](figures/Figure3_EventStudy_By_Type_and_Timing.png)

### 5.3 Counterfactual Scenario Model, Sensitivity, and Credit-Spread Stress Tests

Table 5 and Figure 4 (Panel A) report the eight-year counterfactual balance-sheet outcomes for SAIL from FY2019 to FY2026. Under **Maintain (28% payout)**, cumulative dividends total **₹8,918 crore**, leaving FY2026 borrowings at **₹33,156 crore** (`D/E 0.56x`, `Net Debt/EBITDA 2.68x`, `Interest Coverage 2.98x`)—slightly higher than SAIL's **Actual** FY2026 borrowings of **₹31,928 crore** (`₹8,055 crore` actual dividends) because Maintain imposes a 28% payout in FY2019–FY2020 when SAIL actually paid little or nothing. Cutting the payout by half (**Cut 50%**) frees ₹4,459 crore in cash, saves ₹1,268 crore in pre-tax interest (₹949 crore after 25.17% tax), and lowers FY2026 borrowings by **₹5,408 crore (16.3%)** to **₹27,749 crore** (`D/E 0.43x`, `Net Debt/EBITDA 2.23x`, `Interest Coverage 3.44x`). **Suspending dividends entirely** frees ₹8,918 crore in cash, saves ₹2,536 crore in pre-tax interest, and reduces FY2026 borrowings by **₹10,815 crore (32.6%)**—roughly one-third of Maintain debt—down to **₹22,341 crore** (`D/E 0.32x`, `Net Debt/EBITDA 1.78x`, `Interest Coverage 4.06x`).

Crucially, however, the peak-distress year (**FY2020**) tells a very different story. In FY2020, SAIL's actual borrowings reached ₹54,127 crore, whereas a 28% dividend on FY2020 net profit (₹2,121 crore) equals just **₹594 crore**. Consequently, FY2020 Net Debt/EBITDA shifts by only **0.12x** across extreme policies—from **5.33x** (Maintain) to **5.27x** (Cut 50%) to **5.21x** (Suspend)—and interest coverage moves marginally from **1.93x** to **1.96x**. Thus, dividend retention is a powerful *cumulative* deleveraging lever over an eight-year cycle, but cannot resolve an acute single-year debt spike on its own.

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

Table 6 confirms that the scenario ranking is robust across alternative baseline payouts (20% to 40%), interest-rate shifts (±200 bps on incremental debt), and a demanding **Credit-Spread Stress Test** motivated by Sun et al. (2021). In the payout sensitivity panel, varying the normal payout between 20% and 40% scales FY2026 debt savings from **₹7,725 crore (25.7%)** to **₹15,450 crore (40.9%)**, while FY2020 Net Debt/EBITDA remains stuck between **5.21x and 5.39x** across every assumption. Varying interest rates by ±200 bps on extra/saved debt shifts the Suspend savings modestly between ₹10,252 crore (31.0%) and ₹11,409 crore (34.3%).

More strikingly, Panel C of Table 6 and Figure 4 (Panel B) simulate what happens if cutting or suspending dividends triggers a **borrowing-spread penalty applied across SAIL's entire prior-year debt stock** (not merely marginal debt) for all eight years. Even under a severe **+200 bps penalty across all debt**, **Suspend** still finishes FY2026 at **₹27,786 crore**—saving **₹5,371 crore (16.2%)** relative to Maintain (₹33,156 crore). Under a +100 bps penalty, Suspend still saves **₹8,175 crore (24.7%)**, while Cut 50% saves **₹2,621 crore** (₹30,535 crore vs. ₹33,156 crore). Only under an implausibly large, permanent +200 bps spread penalty applied simultaneously to all existing debt does Cut 50% (₹33,490 crore) approach Maintain.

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

Synthesizing the scenario simulations with the sector event study resolves the central empirical tension raised in our conceptual framework. First, consistent with **Prediction 1**, dividend policy operates primarily as a *medium-term compounding mechanism* rather than an acute crisis cure. In FY2020, SAIL's debt stood at ₹54,127 crore against ₹594 crore of counterfactual normal dividends; skipping a single year's distribution barely touched distress multiples (`5.21x` vs. `5.33x` Net Debt/EBITDA). Real deleveraging in FY2021–FY2022 came from ₹54,417 crore of combined operating cash flows. Yet over eight years, refraining from a 28% payout accumulates ₹8,918 crore in retained cash plus ₹2,536 crore in pre-tax interest savings, cutting FY2026 debt by nearly one-third—demonstrating that sustained payout discipline can materially reshape capital structure across a commodity cycle, consistent with Bulan et al. (2007) and Kumar and Vergara-Alert (2020).

Second, consistent with **Prediction 2** and Pettenuzzo et al. (2023), Indian steel equities did not impose a systematic short-window penalty on partial dividend cuts (`CAR [0,+1] = 0.00%`; `CAR [−3,+3] = −1.40%`, or `−0.30%` excluding Jindal Steel's outlier). Investors in cyclical commodity sectors appear to recognize that dividends fluctuate with steel spreads, particularly following windfall payouts (such as SAIL's ₹8.75/share in FY2022 and JSW Steel's ₹17.35/share in FY2022). Moreover, our credit-spread stress test addressing **Prediction 3** demonstrates that even if cutting dividends widened borrowing spreads across *all* debt by +100 to +200 bps (the Sun et al., 2021 channel), full suspension still leaves SAIL meaningfully less leveraged than Maintain.

Third, institutional ownership shapes practical feasibility. Because SAIL is a government-controlled central public-sector enterprise (CPSE), dividend policy does not operate in a purely private shareholder–creditor vacuum: public-sector dividend norms and sovereign fiscal expectations create pressure to distribute cash once profitability returns. That institutional reality helps explain why SAIL paid zero or token dividends during its FY2017–FY2020 distress years, yet immediately reverted to a ~28% payout ratio once earnings recovered in FY2021–FY2026.

### 6.2 Limitations

Seven transparent limitations qualify our findings:
1. **Small Cut Sample (`n = 9` cuts; `3` for SAIL):** Event-study averages are descriptive rather than formal causal proof, with only Jindal Steel May 2023 exceeding the 2-SD significance threshold.
2. **SAIL's Cuts Occurred Post-Deleveraging:** During SAIL's acute distress (FY2017–FY2020), payouts were already nil or token; its three cuts occurred in FY2023–FY2025 when D/E was moderate (`0.56x–0.64x`), preventing direct observation of a SAIL cut under distress.
3. **Partial Cuts Only:** All nine peer and SAIL cuts were partial reductions (`−20%` to `−83%`) in profitable years rather than full `0%` omissions; complete suspensions could elicit stronger negative signals (Pettenuzzo et al., 2023).
4. **Confounding Earnings and Macro/Tax Releases:** Most announcements are final dividends released concurrently with annual financial results (and two 2020 cuts overlapped COVID-19 and the 2020 DDT abolition, addressed via our ex-2020 check).
5. **Seven Older Peer Non-Cut Timestamps:** While 29 of 36 events (including all 9 cuts and all 12 SAIL events) have verified clock timing or non-trading-day shifts, seven older peer non-cut filings lacked explicit conclusion timestamps and are bounded via Timing A vs. Timing B sensitivity.
6. **Static Partial-Equilibrium Counterfactual:** The scenario model holds EBITDA, CapEx, and cash balances fixed at actuals and omits formal debt covenants or rating downgrades (mitigated partly via the credit-spread stress test).
7. **Ind AS 116 Debt Convention and PSU Policy:** Consolidated borrowings include lease liabilities (`₹7,123–₹10,265 crore` above ex-Ind AS debt), though counterfactual *debt changes* are invariant to this baseline, and SAIL's PSU status constrains permanent zero-payout policies.

### 6.3 Actionable Recommendation

The combined balance-sheet and market evidence rejects a rigid one-size-fits-all policy and supports a **two-regime conditional dividend rule** for SAIL and comparable leveraged cyclical firms:
- **Regime 1 — Acute Financial Distress (`Net Debt/EBITDA > 4.0x` or `EBIT Interest Coverage < 2.0x`, matching SAIL FY2017–FY2020):** **Suspend dividends (0% payout).** Preserving cash dominates marginal signaling concerns, prevents debt-financed payouts (Mundi & Kumar, 2025), avoids the elevated distress risk documented by Shiblu and Shohfi (2026), and compounds into substantial debt reduction if recovery takes multiple years—while management pairs payout suspension with operational cash-flow and working-capital discipline.
- **Regime 2 — Moderate Leverage / Cyclical Recovery (`Net Debt/EBITDA 2.0x–3.5x`, matching SAIL FY2023–FY2026):** **Adopt a 50% partial cut (~14% flexible payout) rather than either rigid maintenance or permanent suspension.** A 50% partial cut captures half of the multi-year deleveraging benefit (saving ₹5,408 crore and lifting FY2026 interest coverage from `2.98x` to `3.44x`), avoids extreme full-suspension signaling risk (Pettenuzzo et al., 2023), aligns with the muted Indian steel market reaction to partial cuts, and accommodates CPSE stakeholder dividend expectations while preserving balance-sheet resilience for capital expenditure cycles.

---

## 7. Conclusion

Returning to our opening question—whether a highly leveraged firm should suspend dividends to reduce debt or maintain them to protect investor confidence—this study shows that the answer depends critically on **time horizon and leverage regime**. Applied to SAIL over FY2017–FY2026, skipping dividends cannot rescue a single peak-distress year on its own (`5.21x` vs. `5.33x` Net Debt/EBITDA in FY2020), where operating cash flows govern survival. Over an eight-year cycle, however, dividend suspension reduces FY2026 borrowings by nearly one-third (₹10,815 crore), and a 50% cut achieves half of that gain (₹5,408 crore)—benefits that remain robust even under a +200 bps credit-spread penalty across all debt. Simultaneously, verified-timing event evidence across 36 Indian steel announcements reveals no systematic equity penalty for partial dividend cuts (`CAR [0,+1] = 0.00%`; `CAR [−3,+3] = −1.40%`, or `−0.30%` excluding one outlier). A regime-contingent policy—suspending payouts during acute distress and shifting to a calibrated 50% partial cut during moderate recovery—offers leveraged cyclical firms the strongest balance between financial stability and shareholder confidence. Future research could extend this framework by examining multi-sector Indian CPSEs with explicit debt-covenant schedules and post-2020 dividend smoothing regressions.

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
| **Claude (Anthropic)** | Project ideation, candidate firm selection criteria, and guideline coverage/gap reviews. | Cross-checked all structural suggestions directly against the course guidelines PDF and verified every theoretical citation manually. |
| **ChatGPT (OpenAI)** | Initial company screening comparisons, ratio-formula checks (EBIT vs. EBITDA interest coverage), and preliminary Excel audit checklists. | Verified all ratio definitions against corporate-finance lecture standards and reconciled Screener.in consolidated accounting lines directly from `S A I L.xlsx`. |
| **Gemini (Google)** | Troubleshooting `yfinance` data extraction scripts, drafting exploratory event-study/scenario structures, and debt-reconciliation diagnostics. | Replaced exploratory scripts with deterministic calculations; corrected shifting peer dates and `Close` vs. adjusted-price discrepancies directly against raw CSVs and exchange filings. |
| **Antigravity (Google DeepMind)** | Auditing the final workbook against raw CSVs, verifying remaining announcement dates/clock times and academic citations, adding OLS market-model / ex-2020 / credit-spread stress checks, generating PNG charts, and formatting assistance. | Every AR/CAR figure was cross-checked to machine precision (`3.54e-16` max diff) against the 6 raw CSVs; all 1,332 Excel formulas were inspected with zero formula errors; all figures were visually inspected; and all citations were verified against published records. |

---

## Appendix B: Division of Work and Supporting Files Guide

### B.1 Team Member Contributions (The Leverage League)

| Member | Primary Contributions |
| :--- | :--- |
| **Bandaru Jaya Akshitha** | Sourced and reconciled SAIL's consolidated FY2017–FY2026 financial statements (`S A I L.xlsx`), verified Ind AS 116 lease-liability adjustments, computed historical leverage/coverage ratios, and contributed to literature synthesis. |
| **Uppu Mokshith Royal** | Collected historical dividend announcements and daily adjusted stock/index prices (`yfinance` CSVs), audited all 36 BSE/NSE announcement dates and release timestamps, executed the event study and robustness checks (`analysis_robustness.py`), and coordinated final deliverables. |
| **Prajna Sharma** | Designed and built the dynamic FY2019–FY2026 counterfactual scenario model (*Maintain*, *Cut 50%*, *Suspend*), conducted payout, interest-rate, and credit-spread sensitivity analyses, and coordinated literature integration and final paper editing. |

### B.2 Mapping of Tables and Figures to Supporting Files

- **Table 1 & Figure 1:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`SAIL Data` sheet) and `S A I L.xlsx` (`Data Sheet`).
- **Tables 2–4 & Figures 2–3:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Events`, `Event Summary`, `Timing & Robustness`, `Date Verification` sheets) and `analysis_robustness.py` (reading the six raw CSVs in `corp fin PROJECT/`).
- **Tables 5–6 & Figure 4:** `Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx` (`Scenarios`, `Scenario Summary`, `Sensitivity` sheets).
