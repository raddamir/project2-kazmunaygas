"""
make_reports.py - builds memo.pdf and data_note.pdf (1 page each).
All numbers are read from results_summary.json and data_dictionary.csv,
which analysis.ipynb writes. Run the notebook first, then:  python make_reports.py
"""
import json
import pathlib

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = pathlib.Path(__file__).parent
R = json.loads((HERE / "results_summary.json").read_text())

# DejaVu has Cyrillic; fall back to Helvetica if missing
try:
    pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
    pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
    F, FB = "DV", "DVB"
except Exception:
    F, FB = "Helvetica", "Helvetica-Bold"

RED = colors.HexColor("#c0392b")
GREY = colors.HexColor("#555555")


def style(size, bold=False, color=colors.black, lead=None, space=0):
    return ParagraphStyle("s", fontName=FB if bold else F, fontSize=size, leading=lead or size * 1.25,
                          textColor=color, alignment=TA_LEFT, spaceAfter=space)


def p(v, d=4):
    """p-value as text, always used after 'p ' (gives 'p < 0.001' or 'p = 0.0123')."""
    return "< 0.001" if v < 0.001 else f"= {v:.{d}f}"


# ---------------------------------------------------------------- memo.pdf
def memo():
    p1 = R["Pair 1: AI-92 m/m change, repair vs normal"]
    p2 = R["Pair 2: share of AI-92 jumps >=2%, repair vs normal"]
    p3 = R["Pair 3: AI-92 premium, far vs near cities"]
    p3c = R["Pair 3 robustness: one average per city"]
    r2 = R["Robust 2: zone-month averages, repair vs normal"]
    r3 = R["Robust 3: month after repair vs other months"]
    r1 = R["Robust 1: summer diesel m/m, repair vs normal"]
    meta = R["meta"]
    n1 = int(p1["n A"] + p1["n B"])
    p4 = R["Pair 4: running plants' output ratio, other plant down vs not"]
    p5 = R["Pair 5: national output ratio, repair month vs not"]

    doc = SimpleDocTemplate(str(HERE / "memo.pdf"), pagesize=A4, leftMargin=13 * mm, rightMargin=13 * mm,
                            topMargin=8 * mm, bottomMargin=6 * mm, title="Memo - KazMunayGas refining bottleneck",
                            author="Rad Damir")
    body = style(8.1, lead=10.0)
    lab = style(8.1, bold=True, color=RED, lead=10.0)
    s = []
    s.append(Paragraph("When one refinery stops, its whole zone pays: the refining bottleneck at KazMunayGas", style(14, True, lead=17)))
    s.append(Paragraph("DA Project 2, Task 2 · Rad Damir · Group 01-N · December 2026 · real data: stat.gov.kz (Taldau), "
                       f"{meta['rows_clean']:,} city-months, {meta['cities']} cities, {meta['period']}", style(8, color=GREY, space=4)))

    rows = [
        ("Problem",
         "Kazakhstan produces plenty of crude oil, but drivers, farms and trucking firms still face sudden AI-92 price jumps, "
         "fuel sold only with coupons (North Kazakhstan, Oct 2025) and emergency imports of gasoline from Russia during refinery repairs (2023, 2024)."),
        ("Bottleneck",
         "<b>The refining step during planned repair stops.</b> Three KMG refineries (Atyrau 5.5, Pavlodar 6.0, Shymkent 6.0 Mt/yr) ran at "
         "<b>99%, 91% and 95%</b> utilization in 2024 (KMG Annual Report 2024). There is no spare plant. Each stops for about a month most years, "
         "and in Oct–Nov 2024 KMG had to import 19,135 t of AI-92 to cover the deficit."),
        ("H1",
         "In months when the refinery serving a city's zone is in repair, the AI-92 price in that city rises faster than in normal months."),
        ("H0",
         f"The average monthly AI-92 price change is the same in repair months and normal months. Welch t-test on {n1:,} city-months. "
         "Repair month = refinery's gasoline output below 60% of its own 12-month median (rule fixed before testing; it flags the announced Pavlodar stop of July 2025)."),
        ("Result",
         f"<b>H0 rejected.</b> Repair months: <b>+{p1['mean A']:.2f}%</b> vs +{p1['mean B']:.2f}% a month "
         f"(<b>+{p1['difference A-B']:.2f} p.p.</b>, p {p(p1['p-value'])}, Cohen d = {p1['Cohen d']:.2f}). "
         f"Pair 2: price jumps of 2% or more happen in <b>{p2['mean A']:.1f}%</b> of repair city-months vs {p2['mean B']:.1f}% "
         f"(chi-square = {p2['chi2']:.1f}, p {p(p2['p-value'])}: H0 rejected). The month <i>after</i> a repair is even worse: +{r3['mean A']:.2f}% vs +{r3['mean B']:.2f}% (p {p(r3['p-value'])}). "
         f"Summer diesel shows the same pattern (+{r1['mean A']:.2f}% vs +{r1['mean B']:.2f}%). "
         f"Pair 3, the competing reason (distance from refinery): far cities pay +{p3['difference A-B']:.2f} p.p. more at city-month level (H0 rejected), "
         f"but on city averages H0 is not rejected (p = {p3c['p-value']:.2f}). So distance is not the main cause. "
         f"Limit: with only {int(r2['n A'])} repair zone-months, the zone-average test is not significant (p = {r2['p-value']:.2f})."),
        ("Own bottleneck (bonus)",
         f"Tested at the plants, not only at the pumps (Pairs 4–5, pre-registered). "
         f"<b>Pair 4: H0 rejected</b> (p {p(p4['p-value'], 3)}): when one refinery stops, the others run at {p4['mean A']:.2f}× their normal vs {p4['mean B']:.2f}×, "
         f"so KMG's claim that it raised output elsewhere is supported. <b>Pair 5: H0 rejected</b> (p {p(p5['p-value'])}): national gasoline output "
         f"still falls to {p5['mean A']:.2f}× normal vs {p5['mean B']:.2f}×. Only about <b>{p5['covered_share_of_lost_volume']*100:.0f}%</b> of the lost volume is covered "
         f"({meta['bonus_lost_kt']:,.0f} kt lost, {meta['bonus_national_shortfall_kt']:,.0f} kt national shortfall, {meta['bonus_repair_months']} repair months). "
         "This is a binding capacity constraint, not a logistics, customs or queue problem."),
        ("Advice",
         "<b>1. Exploit</b> the refineries: never let two plants stop in the same quarter; move stops to low-demand months; finish the move to a 3-year repair cycle. "
         "<b>2. Subordinate</b> the chain to the repair calendar: fill zone depots and book rail swaps and imports 2 months <i>before</i> each stop "
         "(the price shock lasts into the month after). "
         "<b>3. Elevate:</b> the Shymkent (6→12 Mt) and Pavlodar (6→9 Mt) expansions target the true constraint; ship to the zone that loses its plant, not by default routes. "
         "<b>Check the fix (A/B):</b> apply the pre-stocking rule in one zone first. "
         "H0: the average AI-92 price change in repair months is the same before and after the rule (vs a zone without it)."),
    ]
    t = Table([[Paragraph(a, lab), Paragraph(b, body)] for a, b in rows], colWidths=[25 * mm, 159 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -2), 0.4, colors.HexColor("#dddddd")),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2)]))
    s.append(t)
    s.append(Spacer(1, 2))
    img1 = Image(str(HERE / "fig_main_result.png"), width=91 * mm, height=31.5 * mm)
    img2 = Image(str(HERE / "fig_bonus_result.png"), width=91 * mm, height=31.5 * mm)
    s.append(Table([[img1, img2]], colWidths=[93 * mm, 93 * mm], style=[("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    s.append(Paragraph("Left: Pairs 1–2 (prices; 95% CI). Right: Pairs 4–5 (refinery output vs normal). Below: process map, bottleneck in red; "
                       "the refinery-level map is in process_map_bonus.png. All tests and robustness checks: analysis.ipynb. Hypotheses committed before testing: hypotheses.md.",
                       style(6.8, color=GREY, lead=8.2)))
    s.append(Image(str(HERE / "process_map.png"), width=138 * mm, height=46 * mm))
    src = ("<b>Sources.</b> Data: stat.gov.kz Taldau, index 703115 (fuel prices by city) and 701608 (output by region), taldau.stat.gov.kz/ru/Api/Dev. "
           "Evidence: KMG Annual Report 2024, downstream section, pp. 86–93 (ar2024.kmg.kz/pdf/ar/ru/strategic-report_operating-review_downstream.pdf); Ministry of Energy, refinery modernization results (gov.kz/memleket/entities/energo/press/article/details/557); "
           "Inbusiness.kz, 11.05.2026, repair schedule set so plants do not stop together (inbusiness.kz/ru/news/v-kazahstane-raspisali-grafik-remontov-npz); "
           "Sputnik Kazakhstan, 21.05.2025, Pavlodar stop 18 Jun – 17 Jul 2025 (ru.sputnik.kz/20250521/na-mesyats-ostanovyat-rabotu-pavlodarskogo-npz--53729819.html); "
           "NUR.KZ, 01.07.2023, AI-95 imports from Russia due to Shymkent repair (nur.kz/nurfin/economy/2027137); "
           "Tengrinews, 31.10.2025, AI-92 sold by coupons in North Kazakhstan (tengrinews.kz/kazakhstan_news/defitsit-avtogaza-voznik-na-severe-kazahstana-584559); "
           "Lada.kz, 24.08.2026, Pavlodar repair postponed; expansions 6→9 and 6→12 Mt (lada.kz/kazakhstan-news/157212). Full list: sources.md.")
    s.append(Paragraph(src, style(6.5, color=GREY, lead=8)))
    doc.build(s)


# ---------------------------------------------------------- data_note.pdf
def data_note():
    dd = pd.read_csv(HERE / "data_dictionary.csv")
    meta = R["meta"]
    doc = SimpleDocTemplate(str(HERE / "data_note.pdf"), pagesize=A4, leftMargin=11 * mm, rightMargin=11 * mm,
                            topMargin=9 * mm, bottomMargin=7 * mm, title="Data note - KazMunayGas refining bottleneck",
                            author="Rad Damir")
    h = style(8.2, True, lead=10, space=1)
    b = style(6.9, lead=8.4, space=2)
    s = [Paragraph("Data note: AI-92 prices and refinery output, Kazakhstan 2014–2026", style(12.5, True, lead=15)),
         Paragraph(f"Rad Damir · 01-N · data_clean.csv: {meta['rows_clean']:,} rows × {meta['cols_clean']} columns, one row = one city × one month, "
                   f"{meta['cities']} cities, {meta['period']}. Downloaded 13 Dec 2026.", style(7.5, color=GREY, space=3)),
         Paragraph("1. Where the data comes from (100% real, official, no simulation)", h),
         Paragraph("Bureau of National Statistics of Kazakhstan (stat.gov.kz), open API Taldau, no login. "
                   "<b>(a)</b> Index 703115 «Цены на продукты нефтепереработки»: retail price of AI-92, AI-95, AI-98, summer and winter diesel, tenge per litre, monthly, by city "
                   "(stat form Ц-101). <b>(b)</b> Index 701608 «Произведено продукции в натуральном выражении»: motor gasoline output, thousand tonnes, monthly, by region. "
                   "URLs: taldau.stat.gov.kz/ru/NewIndex/GetIndex/703115 and /701608; API: taldau.stat.gov.kz/ru/Api/Dev. Exact query of every file: raw_sources/*.json "
                   "and the <i>source</i> column of data_raw.csv. fetch_data.py re-downloads everything. "
                   "Added by us: city and refinery coordinates (public map positions) → distance and nearest-refinery zone.", b),
         Paragraph("2. What is in it (data dictionary)", h)]
    hdr = ["column", "meaning", "type", "unit", "allowed range", "missing-value code"]
    data = [hdr] + dd[["column", "meaning", "type", "unit", "allowed_range", "missing_value_code"]].values.tolist()
    cs = style(5.7, lead=6.6)
    data = [[Paragraph(str(x), cs) for x in r] for r in data]
    t = Table(data, colWidths=[34 * mm, 70 * mm, 15 * mm, 20 * mm, 26 * mm, 23 * mm], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#eeeeee")), ("GRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#bbbbbb")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 0.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
                           ("LEFTPADDING", (0, 0), (-1, -1), 2), ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
    s += [t, Spacer(1, 3),
          Paragraph("3. How raw became clean (full code: analysis.ipynb, sections 1–4)", h),
          Paragraph("Text → numbers; «x» (hidden by the stat office for confidentiality) → empty. MMYYYY → date. 0 exact duplicates, 0 duplicate keys. "
                    "Shymkent's two codes (511010000 to 2017, 790000000 from 2019) merged; they never overlap. Long → wide (one column per fuel). "
                    "National price moved to its own column. Generic diesel series (2011–2015 only) dropped in favour of summer/winter. "
                    "Shymkent refinery output = national − all shown regions (it is hidden); left empty when Atyrau or Pavlodar is hidden. "
                    "Outliers: 3×IQR finds price changes outside −2.0%…+2.7%; they fall on the same month in 17–19 cities (devaluation 2014–15, 2021, 2023), "
                    "so they are real market events and are <b>kept</b>; 0 impossible values. Rows without an AI-92 price removed (target not invented).", b),
          Paragraph("4. What is missing", h),
          Paragraph("Villages, small towns and highway stations; queue length and coupon rationing; real delivery routes (zones are nearest-refinery assumptions); "
                    "Pavlodar output after Nov 2025 and Shymkent output (derived); Shymkent prices for 2018; Konaev before 2022; mini-refineries are inside "
                    "the Shymkent residual; actual repair dates (inferred from output, checked against the announced Pavlodar stop of July 2025).", b),
          Paragraph("5. Bias check", h),
          Paragraph("Only 20 regional centres are covered, so local shocks in villages and on highways, where shortages are reported most, are missing. "
                    "This likely <b>understates</b> the effect. In many months AI-92 and diesel prices were capped or frozen by the government "
                    "(caps until 30 Jan 2025, a freeze from 16 Oct 2025). Then a repair causes queues and imports, not a price change, which pushes the test "
                    "<b>towards «no difference»</b>. Planned repairs are prepared with stocks, which also weakens the signal. Nearest-refinery zones mix in deliveries "
                    "from other zones, which blurs the groups. City-months within one zone move together, so p-values at city-month level are optimistic. "
                    "The zone-month robustness check (not significant) shows this. Period 2014–2026 covers two devaluations and the 2025 deregulation.", b),
          Paragraph("6. Bonus tables (same raw data, analysis.ipynb section 8)", h),
          Paragraph(f"<b>data_refinery_month.csv</b> ({R['meta']['rows_refinery_month']} rows): date (month), refinery (Atyrau/Pavlodar/Shymkent), output_kt (gasoline, thousand t), "
                    "median12_kt (median of previous 12 months), output_ratio (output/median, 0–3), own_down and other_down (0/1, empty = output hidden), "
                    "measured_directly (0 = Shymkent residual). Jan 2014 – Nov 2025. "
                    f"<b>data_national_month.csv</b> ({R['meta']['rows_national_month']} rows): national_kt, national_median12_kt, national_ratio, any_down, "
                    "stopped_plants_shortfall_kt, national_shortfall_kt (thousand t). Jan 2015 – Nov 2025. Repair rule checked against KMG's own list of 2024–2025 repairs: "
                    "every reported stop episode is flagged except a short catalyst change (Feb 2025).", b),
          Paragraph("7. What the data must NOT be used for", h),
          Paragraph("Judging a single filling-station chain or a company's pricing; forecasting a city's future price; claims about villages or highways; "
                    "proving causality for one specific repair; any personal-level conclusion (the data has no personal data: no names, phones, IIN or addresses).", b)]
    doc.build(s)


if __name__ == "__main__":
    memo()
    data_note()
    from pypdf import PdfReader
    for f in ("memo.pdf", "data_note.pdf"):
        print(f, "pages:", len(PdfReader(HERE / f).pages))
