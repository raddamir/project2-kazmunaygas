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
