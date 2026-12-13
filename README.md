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
| **Bottleneck** | **The refining step.** 3 KMG refineries, about 17 Mt/year, no spare plant. Each stops for about 1 month most years, and its zone has no backup. |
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

**How to read this honestly.** The repair effect is clear at city-month level, in two different tests, and for both gasoline and diesel.
It is not significant when cities are averaged into zone-months, because then there are only 35 repair zone-months.
So the effect is real but the evidence is moderate, not overwhelming.
Distance from the refinery adds a small steady premium at city-month level, but this does not hold on city averages. Logistics is not the main cause.
Full numbers: [`results_summary.csv`](results_summary.csv).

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
