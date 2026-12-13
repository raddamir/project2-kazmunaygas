# When one refinery stops, its whole zone pays: the refining bottleneck at KazMunayGas

**DA Project 2, Task 2 · Rad Damir · Group 01-N · December 2026**

Kazakhstan has plenty of crude oil, but only **3 large refineries** (KazMunayGas: Atyrau, Pavlodar, Shymkent) and no spare one.
This repo uses **100% real official data** from stat.gov.kz (2,805 city-months, 20 cities, 2014–2026).
It tests whether AI-92 prices jump in the cities whose refinery is stopped for repair.

![process map](process_map.png)

## The answer in 6 lines (same as `memo.pdf`)

| | |
|---|---|
| **Problem** | Drivers, farms and trucking firms face sudden AI-92 price jumps, fuel sold only with coupons (North Kazakhstan, Oct 2025) and emergency gasoline imports from Russia during refinery repairs (2023, 2024). |
| **Bottleneck** | **The refining step during planned repair stops.** 3 KMG refineries at **99% / 91% / 95%** utilization in 2024 (KMG Annual Report), no spare plant. When one stops for about a month, the others cover only about 44% of the lost gasoline (Pairs 4–5). |
| **H1** | In months when the refinery serving a city's zone is in repair, the AI-92 price in that city rises faster than in normal months. |
| **H0** | The average monthly AI-92 price change is the same in repair months and normal months (Welch t-test, 2,564 city-months). |
| **Result** | **H0 rejected.** Repair months: **+1.32%** vs +0.48% a month (**+0.85 p.p.**, p < 0.001, Cohen d = 0.31). Jumps of 2% or more: **21.4%** vs 12.3% of city-months (chi-square = 14.4, p < 0.001: H0 rejected). The month after a repair: +1.90% vs +0.43%. Competing reason (distance): not robust (p = 0.27 on city averages). |
| **Advice** | **Exploit:** never stop two plants in one quarter; finish the move to a 3-year repair cycle. **Subordinate:** fill zone depots and book imports and rail swaps 2 months before each stop. **Elevate:** the Shymkent (6→12 Mt) and Pavlodar (6→9 Mt) expansions target the true constraint. **A/B check:** roll out pre-stocking in one zone first and test H0 "AI-92 change in repair months is the same before and after". |

![main result](fig_main_result.png)

## All hypothesis tests (pre-registered in [`hypotheses.md`](hypotheses.md), committed before any test)

| Test | Group A | Group B | Difference | p-value | Decision |
|---|---|---|---|---|---|
| **Pair 1**: AI-92 m/m change, Welch t-test | repair month: +1.325% (n=220) | normal: +0.477% (n=2,344) | +0.85 p.p., d = 0.31 | 0.0003 | **H0 rejected** |
| **Pair 2**: share of ≥2% jumps, chi-square | repair: 21.4% | normal: 12.3% | +9.0 p.p., V = 0.08 | 0.0001 | **H0 rejected** |
| **Pair 3**: AI-92 premium vs national, far vs near cities | far: −0.03% | near: −0.67% | +0.64 p.p. | < 0.0001 | H0 rejected |
| Pair 3, one average per city (n = 10 + 10) | far: +0.06% | near: −0.74% | +0.81 p.p. | 0.27 | H0 not rejected |
| Robust 1: summer diesel m/m | repair: +2.35% | normal: +0.69% | +1.66 p.p. | < 0.0001 | H0 rejected |
| Robust 2: zone-month averages (n = 35 + 380) | repair: +1.14% | normal: +0.49% | +0.65 p.p. | 0.23 | H0 not rejected |
| Robust 3: month after a repair | +1.90% | +0.43% | +1.47 p.p. | < 0.0001 | H0 rejected |
| **Pair 4** (bonus): running refinery output ÷ its normal, Welch | another plant down: 1.131× (n=67) | none down: 1.034× (n=306) | +0.097 (≈ +12 kt/month per plant) | 0.010 | **H0 rejected** |
| Pair 4, Atyrau + Pavlodar only | 1.166× (n=43) | 1.034× (n=204) | +0.132 | 0.010 | H0 rejected |
| **Pair 5** (bonus): national gasoline output ÷ its normal, Welch | repair month: 0.875× (n=33) | normal: 1.073× (n=97) | −0.199, d = −1.61 | < 0.0001 | **H0 rejected** |

**How to read this honestly.** The repair effect is clear at city-month level, in two different tests, and for both gasoline and diesel.
It is not significant when cities are averaged into zone-months, because then there are only 35 repair zone-months.
So the effect is real but the evidence is moderate, not overwhelming.
Distance from the refinery adds a small steady premium at city-month level, but this does not hold on city averages. Logistics is not the main cause.
Full numbers: [`results_summary.csv`](results_summary.csv).

## Original Bottleneck Discovery: bonus analysis

**Original bottleneck:** throughput capacity at the **refining stage during planned repair stops (ППР)** at KazMunayGas's three domestic refineries.
The refineries run at 91–99% utilization and there is no spare plant. Full analysis: `analysis.ipynb`, section 8. Hypotheses: addendum in [`hypotheses.md`](hypotheses.md), committed before Pairs 4–5 were run.

![bonus process map](process_map_bonus.png)

### How we chose it: 4 KMG candidates compared

| Candidate | Stage | Public evidence | Real testable data? | Different from brief examples? | Verdict |
|---|---|---|---|---|---|
| **A. Refining capacity during repair stops** | Refining (KMG owns and operates Atyrau 99.5%, Pavlodar 100%, Shymkent 49.7%) | KMG Annual Report 2024, Ministry of Energy, 9 news sources (see `sources.md`) | **Yes:** stat.gov.kz monthly output by refinery region + prices, 2014–2026 | **Yes:** a capacity loss at a fixed processing step; the brief has no refinery or maintenance-capacity example | **Selected** |
| B. CPC export terminal (moorings) | Export transport | Strong (Interfax, Reuters, Bloomberg: output −480 kt after the Nov 2025 attacks) | Partly (monthly output by region) | **No:** close to the brief's "Border and customs: goods wait at one crossing or one route". Also operated by CPC, KMG holds 19% | Rejected |
| C. Sour-gas handling capacity (Kashagan, Karachaganak) | Associated gas processing and reinjection | Strong (S&P Global; KMG AR2022 quoted on Orenburg intake) | **No:** no public monthly gas-processing data; would need simulation | Yes | Rejected: not testable with real data; fields operated by NCOC and KPO, KMG holds 16.88% and 10% |
| D. Mature-field decline (Ozenmunaigas) | Upstream production | Medium (KMG CEO, KMG reports, KASE release) | Weak (annual figures only) | **No:** the brief's Kazatomprom card already lists "output falling at old wells" | Rejected |

### Why A is not one of the brief's examples

The brief's categories are: key input runs short, asset turnaround, last-mile delivery, cost squeeze, approvals, screening errors, scarce skilled people, missing information, short time window, customer service queue, stock-outs, border and customs.
Our constraint is none of these:
- The input (crude oil) is plentiful.
- Nothing waits for paperwork, people, customs or a queue.
- Empty pumps (stock-outs) are only the symptom at the end of the chain.

The constraint is that **one fixed processing step loses most of its capacity for about a month**, and the rest of the system cannot absorb it.
The closest brief category is "asset turnaround" (machines waiting between jobs). But that is about mobile assets idling between tasks, not about a continuous plant losing throughput.

### Evidence: facts vs interpretation

| Documented fact (source) | Our interpretation |
|---|---|
| 2024 utilization: Atyrau **99%**, Pavlodar **91%**, Shymkent **95%** (KMG AR2024, pp. 86–87) | Little slack to replace a stopped plant |
| 2024 repairs: Atyrau Oct, Pavlodar Jun–Jul, Shymkent Mar–Apr; "production was increased at other refineries" (KMG AR2024, pp. 88–89) | A claim we can test with output data (Pair 4) |
| KMG imported **19,135 t AI-92** in Oct–Nov 2024 "to cover the gasoline deficit" (KMG AR2024, pp. 92–93) | Domestic refining could not cover demand during the Oct 2024 stop |
| Ministry plans repairs so that several plants never stop at once (Inbusiness.kz, 11.05.2026); the 2026 Pavlodar repair was postponed to keep fuel flowing (Lada.kz, 24.08.2026) | The ministry manages the refining stage as the constraint |
| Expansion plans: Shymkent 6→12 Mt, a 4th refinery (Ministry of Energy; Kapital.kz) | "Elevate" step already under way |
| AI-92 coupons in North Kazakhstan (Tengrinews, 31.10.2025); imports during the Shymkent repair (NUR.KZ, 01.07.2023) | Market symptoms of the constraint |

### Process map (bonus)

Crude oil in (plentiful) → **primary distillation → secondary units [BOTTLENECK: planned stop, output falls to 10–60% of normal]** → product tanks (reserves run down) → rail/truck → filling stations (price jumps, coupons).

### Possible causes (MECE) and the most plausible one

1. **No spare refining capacity** (plants at 91–99%, no 4th refinery): **most plausible.** It is backed by KMG's utilization figures and by Pairs 4–5.
2. The length and frequency of repairs (annual cycle; the move to 3-year cycles is incomplete).
3. Too small product reserves built before each stop.
4. Import channel limits (Russian export bans, rail logistics).

### Hypotheses and results (pre-registered)

- **Pair 4.** Independent variable: another refinery down (1/0). Dependent variable: running refinery output ÷ its 12-month median. Sample: 373 refinery-months. Welch t-test, α = 0.05.
  - **H1:** output differs when another plant is down.
  - **H0:** output is the same.
  - **Result: H0 rejected (p = 0.010).** Running plants make **1.13×** vs 1.03× their normal. KMG's "increased production at other refineries" is supported.
- **Pair 5.** Independent variable: any refinery down. Dependent variable: national gasoline output ÷ its 12-month median. Sample: 130 months. Welch t-test.
  - **H0:** the same in repair months and normal months.
  - **Result: H0 rejected (p < 0.001).** National output is **0.875×** vs 1.073× normal.
- **Combined (descriptive):** over 33 repair months the stopped plants lost about 2,660 kt. National output fell about 1,480 kt. The other plants covered only about **44%** of the loss.
- **Business reading:** the compensation is real but partial. The rest of the gap reaches drivers as imports, coupons and the price jumps found in Pairs 1–2. That is a binding constraint.

### Goldratt's 5 steps for KMG

1. **Identify:** refining capacity during repair stops (this analysis).
2. **Exploit:** never stop two plants in the same quarter; shorten stops; finish the move to 3-year repair cycles; schedule stops in low-demand months.
3. **Subordinate:** time reserves, rail swaps and import contracts to the repair calendar. Build stocks for the stop month **and the month after**, where the price shock is largest.
4. **Elevate:** Shymkent 6→12 Mt and Pavlodar 6→9 Mt expansions, and the 4th refinery.
5. **Repeat:** once refining has slack, the next constraint is likely product logistics to far regions (Pair 3 shows a small distance premium).

**A/B check of the fix:** apply the pre-stocking rule in one zone first. H0: the national output ratio and the AI-92 price change in repair months are the same before and after the rule, compared against a zone without it.

### Limits

- The Shymkent series is a residual (stat.gov.kz hides it).
- The 60% rule catches the deepest month of each stop, not every day of it. KMG's reported 2024–2025 stops are all flagged except a short catalyst change.
- Repairs cluster in summer and autumn.
- All data is real. **No simulated data is used anywhere in this repo.**

## Files

| File | What it is |
|---|---|
| [`memo.pdf`](memo.pdf) | 1-page memo: problem → bottleneck → H1 → H0 → result → advice |
| [`data_note.pdf`](data_note.pdf) | 1-page data note: sources, data dictionary, cleaning, what is missing, bias check, what the data must not be used for |
| [`data_raw.csv`](data_raw.csv) | Raw data exactly as downloaded (17,028 rows, long format, values as text, `x` = hidden by stat office) |
| [`data_clean.csv`](data_clean.csv) | Clean data: 2,805 rows × 24 columns, one row = one city × one month |
| [`analysis.ipynb`](analysis.ipynb) | Raw → clean → repair flag → tests → charts, with all outputs saved |
| [`hypotheses.md`](hypotheses.md) | Hypotheses, thresholds and tests, fixed and committed **before** testing |
| [`sources.md`](sources.md) | Every source: title, URL, publisher, date, download date, what it shows |
| [`process_map.png`](process_map.png) | Process map with the bottleneck marked |
| [`data_dictionary.csv`](data_dictionary.csv) | Column name, meaning, type, unit, allowed range, missing-value code |
| [`fig_refinery_output.png`](fig_refinery_output.png) | Refinery output with detected repair months |
| [`data_refinery_month.csv`](data_refinery_month.csv) | Bonus: 408 refinery-months (output, 12-month median, ratio, own/other repair flags) |
| [`data_national_month.csv`](data_national_month.csv) | Bonus: 130 national months (output ratio, any repair, volumes lost and covered) |
| [`process_map_bonus.png`](process_map_bonus.png) · [`fig_bonus_result.png`](fig_bonus_result.png) | Bonus: refinery-level process map; Pairs 4–5 chart |
| `raw_sources/` | Original API answers (JSON) with the exact query and download date |
| `fetch_data.py` · `make_reports.py` | Re-download the data · rebuild the two PDFs from the notebook results |

## Data in one paragraph

Two official series from the Bureau of National Statistics (stat.gov.kz, open Taldau API, no login).
**(1)** Index 703115: monthly retail prices of AI-92, AI-95, AI-98 and diesel in 20 regional centres.
**(2)** Index 701608: monthly motor-gasoline output by region. Atyrau region = Atyrau refinery, Pavlodar region = Pavlodar refinery. Shymkent = national total minus the other regions, because stat hides it.
A **repair month** is a month when a refinery's output falls below 60% of its own 12-month median. The rule was fixed before testing, and it flags the publicly announced Pavlodar stop of July 2025.
Each city is assigned to its nearest refinery.
No simulation, no Kaggle, no personal data. Details and the bias check are in [`data_note.pdf`](data_note.pdf).

## Reproduce

```bash
pip install -r requirements.txt
python fetch_data.py          # optional: re-download raw data from stat.gov.kz (overwrites data_raw.csv)
jupyter nbconvert --to notebook --execute analysis.ipynb   # raw -> clean -> tests (same numbers)
python make_reports.py        # optional: rebuild memo.pdf and data_note.pdf
```

The notebook has no randomness (seed fixed anyway). Anyone who runs it on `data_raw.csv` gets the same `data_clean.csv` and the same p-values.
New stat.gov.kz releases can add months, so a fresh download can differ slightly from the committed file. The committed `data_raw.csv` is the one analysed.
