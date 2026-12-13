# Pre-registered hypotheses

**Written and committed on 13 December 2026, before any test was run.**
The git history shows this file was committed before `analysis.ipynb`.
The hypotheses, thresholds and tests below will not be changed after seeing the results.
Every result is reported, including "H0 not rejected".

## The case in one line

KazMunayGas runs Kazakhstan's 3 large refineries (Atyrau, Pavlodar, Shymkent), which have no spare capacity.
When one refinery stops for planned repair, the cities it supplies have no backup refinery.
**Bottleneck = the refining step.**

## Definitions (fixed before testing)

| Term | Exact rule | Columns |
|---|---|---|
| City-month | One city, one calendar month. Window: Feb 2014 – Oct 2026 | `date`, `city` |
| Supply zone | The refinery nearest to the city in a straight line (great-circle km). Real supply contracts are not public, so this is an assumption. | `zone_refinery`, `dist_to_refinery_km` |
| Refinery output | Motor gasoline output, thousand tonnes per month, stat.gov.kz. Atyrau = Atyrau region. Pavlodar = Pavlodar region. Shymkent = national total minus all regions that are shown. Missing if Atyrau or Pavlodar is hidden ("x"). | `zone_gasoline_output_kt` |
| Repair month | Output of the zone refinery is **below 60%** of its own median over the previous 12 months | `zone_refinery_down` (1/0) |
| AI-92 price change | 100 × (price this month / price last month − 1), same city | `ai92_mom_pct` (target) |
| Price jump | `ai92_mom_pct` ≥ 2.0 | `ai92_jump` (1/0) |
| Price premium | 100 × (city AI-92 price / national AI-92 price in the same month − 1) | `ai92_premium_pct` |
| Far city | `dist_to_refinery_km` above the median distance of all cities | `far_from_refinery` (1/0) |

Significance level: **α = 0.05, two-sided.**

## Pair 1: is the bottleneck real? (t-test)

- **Business question:** Do drivers pay more when their zone refinery stops?
- **H1:** In repair months the average monthly change of the AI-92 price is **different (we expect higher)** than in normal months.
- **H0:** The average `ai92_mom_pct` is **the same** in city-months with `zone_refinery_down = 1` and `zone_refinery_down = 0`.
- **Test:** Welch two-sample t-test. Effect size: Cohen's d. We also report both group means.

## Pair 2: do repairs cause price jumps? (chi-square)

- **Business question:** Are sharp price jumps (2% or more in a month) more common when the zone refinery stops?
- **H1:** The share of city-months with `ai92_jump = 1` is **different (we expect higher)** in repair months.
- **H0:** The share of `ai92_jump = 1` is **the same** in repair months and in normal months.
- **Test:** Chi-square test of independence on a 2×2 table. Effect size: Cramér's V. We also report both shares.

## Pair 3: competing reason, transport distance (t-test)

- **Business question:** Is the real problem the distance from the refinery (logistics), not the refinery itself?
- **H1:** Cities far from their refinery pay a **different (we expect higher)** AI-92 price premium than near cities.
- **H0:** The average `ai92_premium_pct` is **the same** for `far_from_refinery = 1` and `far_from_refinery = 0`.
- **Test:** Welch two-sample t-test on city-months. Robustness check: the same test on one average per city.

## Robustness checks (planned now, reported whatever they show)

1. Pair 1 repeated for summer diesel (`diesel_summer_mom_pct`).
2. Pair 1 repeated with one row per zone-month (zone average) instead of one row per city-month, because cities in one zone move together.
3. Pair 1 repeated for a lagged effect: the month **after** a repair month.

## How we read the results

- p < 0.05 → "H0 rejected": the difference is unlikely to be luck.
- p ≥ 0.05 → "H0 not rejected": the difference could be luck.
- We never write "proved".

---

# Addendum: bonus analysis (Pairs 4–5)

**Added on 13 December 2026, after Pairs 1–3 were run but before Pairs 4–5 were run.**
These pairs test the bottleneck **directly, at the refineries**, not through prices.
They test a claim from KazMunayGas's Annual Report 2024 (downstream section): during repair stops, "production was increased at other refineries" («увеличено производство на других НПЗ»).
If the other plants had real spare capacity, refining would not be the bottleneck.

## Extra definitions

| Term | Exact rule | Column (in `data_refinery_month.csv`) |
|---|---|---|
| Refinery-month | One of the 3 refineries (Atyrau, Pavlodar, Shymkent) in one month, Jan 2014 – Nov 2025 (after that Pavlodar is hidden) | `refinery`, `date` |
| Output ratio | Gasoline output / that refinery's own median of the previous 12 months (same as in Pairs 1–2) | `output_ratio` |
| Own repair month | Same 60% rule as before | `own_down` |
| Other plant down | 1 if at least one of the **other two** refineries is in a repair month; 0 if both are normal; empty if unknown | `other_down` |
| National ratio | National gasoline output / national median of the previous 12 months | `national_ratio` (in `data_national_month.csv`) |
| Any plant down | 1 if at least one refinery is in a repair month | `any_down` |

## Pair 4: do the other refineries make up the loss? (t-test)

- **Independent variable:** `other_down` (1 vs 0). **Dependent variable:** `output_ratio`.
- **Sample:** refinery-months where the refinery itself is running normally (`own_down = 0`).
- **H1:** When another refinery is down, the running refineries produce a **different (KMG's claim: higher)** share of their normal output.
- **H0:** The average `output_ratio` of running refineries is **the same** whether or not another refinery is down.
- **Test:** Welch t-test, α = 0.05, two-sided. We also report the 95% confidence interval of the difference, turned into thousand tonnes per month.
- **Business reading:** if H0 is not rejected and the confidence interval is small, the running plants have little room to compensate. That supports refining as the bottleneck. If H0 is rejected with a higher ratio, the plants do compensate, and we report what share of the lost volume they cover.
- **Robustness:** the same test using only Atyrau and Pavlodar, whose output is measured directly (Shymkent is a residual).

## Pair 5: does the loss reach the national total? (t-test)

- **Independent variable:** `any_down` (1 vs 0). **Dependent variable:** `national_ratio`.
- **Sample:** months Jan 2015 – Nov 2025 (a 12-month history is needed).
- **H1:** National gasoline output, relative to normal, is **different (expected lower)** in months when a refinery is down.
- **H0:** The average `national_ratio` is **the same** in months with and without a refinery repair.
- **Test:** Welch t-test, α = 0.05, two-sided.
- **Descriptive add-on (not a test):** share of the lost volume that is covered = 1 − (national shortfall / shortfall of the stopped plants), in thousand tonnes.

The same rules apply: no changes after seeing results, all results reported, never "proved".
