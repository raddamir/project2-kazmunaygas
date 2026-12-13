# Sources

All links were checked on **13 December 2026**. A few news sites (kapital.kz, inform.kz) block automated checks with HTTP 403 but open normally in a browser.

## A. Data files (real, official, used in `data_raw.csv`)

| File | Title | Publisher | URL | Period | Downloaded | What it contains |
|---|---|---|---|---|---|---|
| `raw_sources/prices_703115_*.json` (6 files) | Index 703115 «Цены на продукты нефтепереработки» | Bureau of National Statistics, ASPR RK (stat.gov.kz), Taldau | https://taldau.stat.gov.kz/ru/NewIndex/GetIndex/703115 | Jan 2011 – Jun 2026, monthly | 13.12.2026 | Retail price, tenge/litre, of AI-92, AI-95/96, AI-98, diesel (generic, summer, winter) in 20 regional centres + national average |
| `raw_sources/output_701608_4121800_*.json` (2 files) | Index 701608 «Произведено продукции в натуральном выражении», product 192021500 «Бензин моторный» | same | https://taldau.stat.gov.kz/ru/NewIndex/GetIndex/701608 | Jan 2014 – Oct 2026, monthly | 13.12.2026 | Motor gasoline output by region, thousand tonnes (used to find refinery repair months) |
| `raw_sources/output_701608_4123349_*.json` (2 files) | same index, product 192026500 «Топливо дизельное» | same | same | Jan 2014 – Oct 2026 | 13.12.2026 | Diesel output by region (kept in raw data, not used in tests) |
| API documentation | Taldau API for developers | same | https://taldau.stat.gov.kz/ru/Api/Dev | – | 13.12.2026 | How the queries in `fetch_data.py` are built |

The exact API query for every value is stored in the `source` column of `data_raw.csv` and in the `query` field of each JSON file.
City and refinery coordinates (used for distance and zone) are public map positions of city centres and plant sites, typed into `analysis.ipynb`.

## B. Evidence that the problem and the bottleneck exist (own sources, none are from the brief)

| # | Title | Publisher | Date | URL | What it shows |
|---|---|---|---|---|---|
| 1 | Итоги модернизации НПЗ в 2010–2019 годы | Ministry of Energy RK (gov.kz) | – | https://www.gov.kz/memleket/entities/energo/press/article/details/557 | 3 refineries with **17 Mt/year** total capacity after modernization; planned expansion of Shymkent 6→12 Mt and Atyrau secondary capacity. Capacity is the limit. |
| 2 | В Казахстане расписали график ремонтов НПЗ | Inbusiness.kz | 11.05.2026 | https://inbusiness.kz/ru/news/v-kazahstane-raspisali-grafik-remontov-npz | The Ministry plans repairs so that several large plants **never stop at once**, and repairs are timed around sowing season. The ministry itself treats refinery stops as a market risk. |
| 3 | На месяц остановят работу Павлодарского НПЗ | Sputnik Kazakhstan | 21.05.2025 | https://ru.sputnik.kz/20250521/na-mesyats-ostanovyat-rabotu-pavlodarskogo-npz--53729819.html | Pavlodar refinery stops from **18 June to 17 July 2025**; it builds gasoline and diesel stocks in advance. We used this to check our repair-month rule. |
| 4 | ПНХЗ закроют на ремонт с 18 июня по 17 июля | Kapital.kz (citing KazMunayGas) | 2025 | https://kapital.kz/economic/137115/pnhz-zakroyut-na-remont-s-18-iyunya-po-17-iyulya.html | Same repair, confirmed by KMG's press service; the schedule is approved by the Ministry of Energy. |
| 5 | Казахстан договаривается об импорте бензина АИ-95 из России из-за ремонта на Шымкентском НПЗ | NUR.KZ | 01.07.2023 | https://www.nur.kz/nurfin/economy/2027137-kazahstan-dogovarivaetsya-ob-importe-benzina-ai-95-iz-rossii-iz-za-remonta-na-shymkentskom-npz/ | A repair at one refinery forces **imports** from Russia. The zone has no domestic backup. |
| 6 | Казахстанские АЗС ждут бензин Аи-92 из РФ для сохранения топливного баланса | The Moscow Times (Russian service) | 16.10.2024 | https://ru.themoscowtimes.com/2024/10/16/kazakhstanskie-azs-zhdut-benzin-ai-92-iz-rf-dlya-sokhraneniya-toplivnogo-balansa-a145040 | AI-92 imports needed to keep the fuel balance in Oct 2024. Our data flags an Atyrau repair month in Oct 2024. |
| 7 | Дефицит автогаза возник на севере Казахстана | Tengrinews.kz | 31.10.2025 | https://tengrinews.kz/kazakhstan_news/defitsit-avtogaza-voznik-na-severe-kazahstana-584559/ | AI-92 sold **by coupons** in 7 districts of North Kazakhstan. The problem reaches drivers. |
| 8 | Бензин не отпустил завод на ремонт: что решили сделать в Казахстане | Lada.kz | 24.08.2026 | https://www.lada.kz/kazakhstan-news/157212-benzin-ne-otpustil-zavod-na-remont-chto-reshili-sdelat-v-kazakhstane.html | The 2026 Pavlodar repair was **postponed** to keep fuel flowing. Plans to expand Pavlodar 6→9 Mt and Shymkent 6→12 Mt; move to 3-year repair cycles. |
| 9 | Казахстан планирует поставлять топливо в Центральную Азию к 2030 году | Kapital.kz | 2026 | https://kapital.kz/economic/153945/kazahstan-planiruet-postavlyat-toplivo-v-centralnuyu-aziyu-k-2030-godu.html | Expansion of existing refineries and a **4th refinery** are planned to fully supply the domestic market. |
| 10 | На Шымкентском НПЗ начались ремонтные работы | Kapital.kz (citing KMG) | – | https://kapital.kz/economic/146288/na-shymkentskom-npz-nachalis-remontnye-raboty.html | During a Shymkent repair, shipments come only **from reserves built in advance**. |
| 11 | Argus Рынок Каспия, № 42 | Argus Media | 22.10.2025 | https://view.argusmedia.com/rs/584-BUW-606/images/Argus_Caspian_Markets_2025_10_22.pdf | Retail price caps on AI-92 and diesel were removed on 30 Jan 2025, and prices were frozen again from 16 Oct 2025. Used in the bias check: price rules hide shortages. |

## C. Method

- Goldratt, E. *The Goal*: Theory of Constraints, 5 focusing steps (used for the advice in `memo.pdf`).
- Welch, B. L. (1947), "The generalization of Student's problem when several different population variances are involved", *Biometrika* 34: the Welch t-test.
- Course brief: *Data Analytics: Task 1 & Project 2 Brief* (method, rules, file names).
