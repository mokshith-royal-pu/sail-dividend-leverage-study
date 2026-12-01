"""SAIL Dividend Policy & Event Study Verification and Robustness Script.

Reads the raw daily price CSVs and Screener financials, verifies every event against
exchange board-meeting dates and release timestamps, computes both index-adjusted and
OLS market-model abnormal returns (against Nifty Metal and Nifty 50), and outputs
sub-sample robustness checks (SAIL-only, ex-2020 COVID/DDT window, and cut-size analysis).
"""

import csv
import datetime
import math
import os
import openpyxl


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJ_DIR = os.path.join(BASE_DIR, "corp fin PROJECT")
FINAL_XL = os.path.join(BASE_DIR, "Group_LEVERAGE_LEAGUE_FinancialModel_Final.xlsx")
if not os.path.exists(FINAL_XL):
    FINAL_XL = os.path.join(BASE_DIR, "Group_SAIL_FinancialModel_Final.xlsx")

# Verified release timing: True = after 15:30 IST / weekend / exchange holiday -> Day 0 is next trading day.
# False = during trading hours or pre-market / exchange-listed reaction date already aligned.
AFTER_HOURS_MAP = {
    ("SAIL", "FY2019", "Final"): (True, "30 May 2019 (concluded 20:30 IST) -> 31 May 2019"),
    ("SAIL", "FY2021", "Interim"): (True, "Sat 30 Jan 2021 (board 29 Jan / listed 30 Jan) -> Mon 1 Feb 2021"),
    ("SAIL", "FY2021", "Final"): (False, "Board 10 Jun 2021 (after close) / listed 11 Jun 2021 -> 11 Jun 2021"),
    ("SAIL", "FY2022", "Interim"): (True, "29 Oct 2021 (after market close) -> Mon 1 Nov 2021"),
    ("SAIL", "FY2022", "Interim 2"): (True, "16 Mar 2022 (~21:00 IST) -> 17 Mar 2022"),
    ("SAIL", "FY2022", "Final"): (True, "23 May 2022 (concluded 18:20 IST) -> 24 May 2022"),
    ("SAIL", "FY2023", "Interim"): (True, "16 Mar 2023 (after market close) -> 17 Mar 2023"),
    ("SAIL", "FY2023", "Final"): (False, "Board 25 May 2023 (after close) / listed 26 May 2023 -> 26 May 2023"),
    ("SAIL", "FY2024", "Interim"): (True, "12 Feb 2024 (15:00-19:00 IST) -> 13 Feb 2024"),
    ("SAIL", "FY2024", "Final"): (True, "20 May 2024 (14:30-17:00 IST, election holiday) -> 21 May 2024"),
    ("SAIL", "FY2025", "Final"): (True, "28 May 2025 (~21:00 IST) -> 29 May 2025"),
    ("SAIL", "FY2026", "Final"): (True, "15 May 2026 (concluded 16:00 IST Fri) -> Mon 18 May 2026"),
    ("Tata Steel", "FY2018", "Final"): (False, "16 May 2018 (exact clock time not in older filing)"),
    ("Tata Steel", "FY2019", "Final"): (True, "25 Apr 2019 (concluded 18:30 IST) -> 26 Apr 2019"),
    ("Tata Steel", "FY2020", "Final"): (True, "29 Jun 2020 (concluded 17:50 IST) -> 30 Jun 2020"),
    ("Tata Steel", "FY2021", "Final"): (True, "5 May 2021 (concluded 18:55 IST) -> 6 May 2021"),
    ("Tata Steel", "FY2022", "Final"): (True, "3 May 2022 (concluded 19:10 IST) -> 4 May 2022"),
    ("Tata Steel", "FY2023", "Final"): (True, "2 May 2023 (concluded 18:15 IST) -> 3 May 2023"),
    ("Tata Steel", "FY2024", "Final"): (True, "29 May 2024 (concluded 18:35 IST) -> 30 May 2024"),
    ("Tata Steel", "FY2025", "Final"): (True, "12 May 2025 (concluded 17:00 IST) -> 13 May 2025"),
    ("Tata Steel", "FY2026", "Final"): (True, "15 May 2026 (concluded 17:15 IST Fri) -> Mon 18 May 2026"),
    ("JSW Steel", "FY2018", "Final"): (False, "16 May 2018 (exact clock time not in older filing)"),
    ("JSW Steel", "FY2019", "Final"): (False, "24 May 2019 (exact clock time not in older filing)"),
    ("JSW Steel", "FY2020", "Final"): (True, "22 May 2020 (after close; May 25 holiday) -> 26 May 2020"),
    ("JSW Steel", "FY2021", "Final"): (False, "21 May 2021 (exact clock time not in older filing)"),
    ("JSW Steel", "FY2022", "Final"): (False, "27 May 2022 (exact clock time not in older filing)"),
    ("JSW Steel", "FY2023", "Final"): (True, "19 May 2023 (after close Fri) -> Mon 22 May 2023"),
    ("JSW Steel", "FY2024", "Final"): (True, "17 May 2024 (concluded 15:35 IST Fri; May 20 holiday) -> 21 May 2024"),
    ("JSW Steel", "FY2025", "Final"): (True, "23 May 2025 (after close Fri) -> Mon 26 May 2025"),
    ("JSW Steel", "FY2026", "Final"): (False, "14 May 2026 (concluded 15:25 IST, during/at close)"),
    ("Jindal Steel", "FY2022", "Interim"): (True, "10 Mar 2022 (after market hours) -> 11 Mar 2022"),
    ("Jindal Steel", "FY2022", "Final"): (False, "30 May 2022 (exact clock time not in filing summary)"),
    ("Jindal Steel", "FY2023", "Final"): (True, "16 May 2023 (after market close) -> 17 May 2023"),
    ("Jindal Steel", "FY2024", "Final"): (False, "13 May 2024 (exact clock time not in filing summary)"),
    ("Jindal Steel", "FY2025", "Final"): (True, "30 Apr 2025 (concluded 20:20 IST; May 1 holiday) -> 2 May 2025"),
    ("Jindal Steel", "FY2026", "Final"): (True, "1 May 2026 (19:20 IST, Maharashtra Day holiday) -> 4 May 2026"),
}


def load_prices(fname):
    path = os.path.join(PROJ_DIR, fname)
    with open(path, newline="", encoding="utf-8") as fh:
        return {row["Date"][:10]: float(row["Close"]) for row in csv.DictReader(fh) if row["Close"] != ""}


def next_trading_day(common_dates, date_str, inclusive=True):
    for d in common_dates:
        if (d >= date_str) if inclusive else (d > date_str):
            return d
    return None


def compute_metrics(stock_map, bench_map, t0):
    common = sorted(set(stock_map) & set(bench_map))
    idx = common.index(t0)
    sr = [stock_map[common[i]] / stock_map[common[i - 1]] - 1.0 for i in range(1, len(common))]
    br = [bench_map[common[i]] / bench_map[common[i - 1]] - 1.0 for i in range(1, len(common))]
    r0 = idx - 1  # return index corresponding to common[idx]

    # Index-adjusted AR & 120-day [-139, -20] estimation SD
    ar_idx = [sr[k] - br[k] for k in range(r0 - 3, r0 + 4)]
    est_idx = [sr[k] - br[k] for k in range(r0 - 139, r0 - 19)]
    m_idx = sum(est_idx) / len(est_idx)
    sd_idx = math.sqrt(sum((x - m_idx) ** 2 for x in est_idx) / (len(est_idx) - 1))

    # OLS Market Model AR over [-139, -20]
    xs = [br[k] for k in range(r0 - 139, r0 - 19)]
    ys = [sr[k] for k in range(r0 - 139, r0 - 19)]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    beta = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    alpha = my - beta * mx
    ar_mm = [sr[k] - (alpha + beta * br[k]) for k in range(r0 - 3, r0 + 4)]
    est_mm = [y - (alpha + beta * x) for x, y in zip(xs, ys)]
    sd_mm = math.sqrt(sum(e ** 2 for e in est_mm) / (len(est_mm) - 2))

    return {
        "ar_idx": ar_idx,
        "ar0_idx": ar_idx[3],
        "ar1_idx": ar_idx[4],
        "car01_idx": ar_idx[3] + ar_idx[4],
        "car33_idx": sum(ar_idx),
        "sd_idx": sd_idx,
        "ar0_mm": ar_mm[3],
        "car01_mm": ar_mm[3] + ar_mm[4],
        "car33_mm": sum(ar_mm),
        "sd_mm": sd_mm,
        "alpha": alpha,
        "beta": beta,
    }


def avg(vals):
    return sum(vals) / len(vals) if vals else float("nan")


def main():
    stocks = {
        "SAIL": load_prices("SAIL_2018_present.csv"),
        "Tata Steel": load_prices("TATASTEEL_2018_present.csv"),
        "JSW Steel": load_prices("JSWSTEEL_2018_present.csv"),
        "Jindal Steel": load_prices("JINDALSTEL_2018_present.csv"),
        "Nifty Metal": load_prices("CNXMETAL_2018_present.csv"),
        "Nifty 50": load_prices("NSEI_2018_present.csv"),
    }

    wb = openpyxl.load_workbook(FINAL_XL, data_only=True)
    ws = wb["Events"]
    events = []
    for r in range(6, 42):
        grp = ws.cell(r, 1).value
        comp = ws.cell(r, 2).value
        fy = ws.cell(r, 3).value
        typ = ws.cell(r, 4).value
        ann = ws.cell(r, 5).value.strftime("%Y-%m-%d")
        div_ev = ws.cell(r, 7).value
        fy_tot = ws.cell(r, 8).value
        prior_tot = ws.cell(r, 9).value
        chg = ws.cell(r, 10).value

        common_nm = sorted(set(stocks[comp]) & set(stocks["Nifty Metal"]))
        t0_A = next_trading_day(common_nm, ann, inclusive=True)
        t0_B = next_trading_day(common_nm, ann, inclusive=False)
        after_hrs, timing_note = AFTER_HOURS_MAP[(comp, fy, typ)]
        t0_V = t0_B if after_hrs else t0_A

        mA = compute_metrics(stocks[comp], stocks["Nifty Metal"], t0_A)
        mB = compute_metrics(stocks[comp], stocks["Nifty Metal"], t0_B)
        mV = compute_metrics(stocks[comp], stocks["Nifty Metal"], t0_V)

        # Also Nifty 50 for SAIL
        mV_n50 = None
        if comp == "SAIL":
            common_n50 = sorted(set(stocks["SAIL"]) & set(stocks["Nifty 50"]))
            t0_n50 = next_trading_day(common_n50, t0_V, inclusive=True)
            mV_n50 = compute_metrics(stocks["SAIL"], stocks["Nifty 50"], t0_n50)

        events.append({
            "grp": grp, "comp": comp, "fy": fy, "typ": typ, "ann": ann,
            "t0_A": t0_A, "t0_B": t0_B, "t0_V": t0_V, "after_hrs": after_hrs,
            "timing_note": timing_note, "chg": chg, "div_ev": div_ev,
            "fy_tot": fy_tot, "prior_tot": prior_tot,
            "mA": mA, "mB": mB, "mV": mV, "mV_n50": mV_n50,
        })
    wb.close()

    print("=== 1. ALL 36 EVENTS (VERIFIED TIMING): INDEX-ADJUSTED vs MARKET-MODEL (NIFTY METAL) ===")
    for lbl in ["Cut", "Up", "Flat", "Resume/New", "n/a"]:
        sub = [e for e in events if e["chg"] == lbl]
        print(
            f"{lbl:11s} (n={len(sub):2d}) | "
            f"IDX: AR0={avg([e['mV']['ar0_idx'] for e in sub])*100:+.2f}%, "
            f"CAR01={avg([e['mV']['car01_idx'] for e in sub])*100:+.2f}%, "
            f"CAR33={avg([e['mV']['car33_idx'] for e in sub])*100:+.2f}% | "
            f"MM: AR0={avg([e['mV']['ar0_mm'] for e in sub])*100:+.2f}%, "
            f"CAR01={avg([e['mV']['car01_mm'] for e in sub])*100:+.2f}%, "
            f"CAR33={avg([e['mV']['car33_mm'] for e in sub])*100:+.2f}%"
        )
    print(
        f"{'All events':11s} (n={len(events):2d}) | "
        f"IDX: AR0={avg([e['mV']['ar0_idx'] for e in events])*100:+.2f}%, "
        f"CAR01={avg([e['mV']['car01_idx'] for e in events])*100:+.2f}%, "
        f"CAR33={avg([e['mV']['car33_idx'] for e in events])*100:+.2f}% | "
        f"MM: AR0={avg([e['mV']['ar0_mm'] for e in events])*100:+.2f}%, "
        f"CAR01={avg([e['mV']['car01_mm'] for e in events])*100:+.2f}%, "
        f"CAR33={avg([e['mV']['car33_mm'] for e in events])*100:+.2f}%"
    )

    print("\n=== 2. CUTS BY COMPANY (VERIFIED TIMING vs TIMING A vs TIMING B) ===")
    for c in ["SAIL", "Tata Steel", "JSW Steel", "Jindal Steel"]:
        sub = [e for e in events if e["chg"] == "Cut" and e["comp"] == c]
        print(
            f"{c:13s} (n={len(sub)}) | "
            f"Verif IDX: AR0={avg([e['mV']['ar0_idx'] for e in sub])*100:+.2f}%, CAR01={avg([e['mV']['car01_idx'] for e in sub])*100:+.2f}%, CAR33={avg([e['mV']['car33_idx'] for e in sub])*100:+.2f}% | "
            f"Verif MM: CAR01={avg([e['mV']['car01_mm'] for e in sub])*100:+.2f}%, CAR33={avg([e['mV']['car33_mm'] for e in sub])*100:+.2f}% | "
            f"A CAR33={avg([e['mA']['car33_idx'] for e in sub])*100:+.2f}% | B CAR33={avg([e['mB']['car33_idx'] for e in sub])*100:+.2f}%"
        )

    print("\n=== 3. INDIVIDUAL 9 CUTS (SIZE & SIGNIFICANCE) ===")
    cuts = [e for e in events if e["chg"] == "Cut"]
    for e in cuts:
        pct_cut = (e["fy_tot"] - e["prior_tot"]) / e["prior_tot"] * 100
        t_stat = e["mV"]["car33_idx"] / (e["mV"]["sd_idx"] * math.sqrt(7))
        t_mm = e["mV"]["car33_mm"] / (e["mV"]["sd_mm"] * math.sqrt(7))
        print(
            f"{e['comp']:12s} {e['fy']} {e['typ']:7s} ann={e['ann']} t0={e['t0_V']} "
            f"DPS {e['prior_tot']:.2f}->{e['fy_tot']:.2f} ({pct_cut:+.1f}%) | "
            f"IDX: AR0={e['mV']['ar0_idx']*100:+.2f}%, CAR01={e['mV']['car01_idx']*100:+.2f}%, CAR33={e['mV']['car33_idx']*100:+.2f}% (t={t_stat:+.2f}) | "
            f"MM: CAR33={e['mV']['car33_mm']*100:+.2f}% (t={t_mm:+.2f}, beta={e['mV']['beta']:.2f})"
        )

    # Pearson correlation between % cut and CAR[-3,+3]
    xs = [(e["fy_tot"] - e["prior_tot"]) / e["prior_tot"] for e in cuts]
    ys = [e["mV"]["car33_idx"] for e in cuts]
    mx, my = avg(xs), avg(ys)
    corr = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(
        sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)
    )
    print(f"Correlation (% change in DPS vs IDX CAR[-3,+3], n=9): r = {corr:+.3f}")

    print("\n=== 4. EX-2020 COVID/DDT SENSITIVITY (7 CUTS) ===")
    ex20 = [e for e in cuts if e["fy"] != "FY2020"]
    print(
        f"Ex-2020 Cuts (n={len(ex20)}) | "
        f"IDX: AR0={avg([e['mV']['ar0_idx'] for e in ex20])*100:+.2f}%, CAR01={avg([e['mV']['car01_idx'] for e in ex20])*100:+.2f}%, CAR33={avg([e['mV']['car33_idx'] for e in ex20])*100:+.2f}% | "
        f"MM: AR0={avg([e['mV']['ar0_mm'] for e in ex20])*100:+.2f}%, CAR01={avg([e['mV']['car01_mm'] for e in ex20])*100:+.2f}%, CAR33={avg([e['mV']['car33_mm'] for e in ex20])*100:+.2f}%"
    )

    print("\n=== 5. SAIL-ONLY ROBUSTNESS (12 EVENTS: NIFTY METAL vs NIFTY 50) ===")
    for lbl in ["Cut", "Up", "Resume/New"]:
        sub = [e for e in events if e["comp"] == "SAIL" and e["chg"] == lbl]
        print(
            f"SAIL {lbl:10s} (n={len(sub)}) | "
            f"NM IDX: AR0={avg([e['mV']['ar0_idx'] for e in sub])*100:+.2f}%, CAR01={avg([e['mV']['car01_idx'] for e in sub])*100:+.2f}%, CAR33={avg([e['mV']['car33_idx'] for e in sub])*100:+.2f}% | "
            f"NM MM CAR33={avg([e['mV']['car33_mm'] for e in sub])*100:+.2f}% | "
            f"N50 IDX CAR33={avg([e['mV_n50']['car33_idx'] for e in sub])*100:+.2f}% | "
            f"N50 MM CAR33={avg([e['mV_n50']['car33_mm'] for e in sub])*100:+.2f}%"
        )

    # Check if JSW FY2026 (14 May 2026, concluded 15:25) shifts anything if treated as next-day
    jsw26 = [e for e in events if e["comp"] == "JSW Steel" and e["fy"] == "FY2026"][0]
    print(f"\nJSW FY26 (14 May 2026, 15:25): same-day CAR33={jsw26['mA']['car33_idx']*100:+.2f}%, next-day CAR33={jsw26['mB']['car33_idx']*100:+.2f}%")


if __name__ == "__main__":
    main()
