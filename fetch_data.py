"""
fetch_data.py - downloads the raw data for this project from the official
open API of the Bureau of National Statistics of Kazakhstan (Taldau,
https://taldau.stat.gov.kz/ru/Api/Dev). No login, no API key.

What it downloads
  1. Index 703115 "Цены на продукты нефтепереработки" (retail fuel prices,
     tenge per litre, monthly, by city), 6 fuel types.
  2. Index 701608 "Произведено продукции в натуральном выражении"
     (industrial output in physical units, monthly, by region) for
     motor gasoline (code 192021500) and diesel fuel (code 192026500).
     Taldau keeps 2014-2019 and 2020-2026 under two different
     breakdowns, so both are downloaded.

Output
  raw_sources/*.json   - the API answers exactly as received
  data_raw.csv         - the same numbers stacked into one long table,
                         values kept as text ("x" = hidden by stat office)

Run:  python fetch_data.py
"""
import csv
import datetime as dt
import json
import pathlib
import time
import urllib.request

API = "https://taldau.stat.gov.kz/ru/Api/"
HERE = pathlib.Path(__file__).parent
RAW = HERE / "raw_sources"
RAW.mkdir(exist_ok=True)

FUELS = {  # term id in dictionary 82 -> label
    699412: "Бензин АИ-92",
    699414: "Бензин АИ-95, АИ-96",
    699408: "Бензин АИ-98",
    699417: "Дизельное топливо",
    653237: "Дизельное топливо летнее",
    653238: "Дизельное топливо зимнее",
}
PRODUCTS = {  # term id in dictionary 1973 -> label
    4121800: "Бензин моторный",
    4123349: "Топливо дизельное",
}
# (label, extra term, extra dictionary) for the two output breakdowns
OUTPUT_SEGMENTS = [
    ("2014_2019", 741917, 776),  # "Тип местности: Всего"
    ("2020_2026", 741927, 90),   # "Размерность предприятий: Всего"
]
RK = 741880  # Republic of Kazakhstan


def get_json(path, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(API + path, timeout=180) as r:
                return json.load(r)
        except Exception as e:  # network hiccup: wait and retry
            if i == tries - 1:
                raise
            print("  retry", i + 1, e)
            time.sleep(5 * (i + 1))


def save(name, obj):
    (RAW / name).write_text(json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf-8")


def rows_from_tree(nodes, source, index_id, product_id, product_name, segment):
    out = []
    for n in nodes:
        for k, v in n.items():
            if k.startswith("y") and len(k) == 7 and k[1:].isdigit():
                out.append({
                    "source_index": index_id,
                    "segment": segment,
                    "product_id": product_id,
                    "product_name": product_name,
                    "geo_id": n["id"],
                    "geo_kato": n.get("code"),
                    "geo_name": n["text"],
                    "unit": n.get("measureName", ""),
                    "period_mmyyyy": k[1:],
                    "value_raw": v,
                    "source": source,
                })
    return out


def main():
    today = dt.date.today().isoformat()
    rows = []

    # 1. Fuel prices by city
    for fid, fname in FUELS.items():
        q = (f"GetIndexTreeData?p_measure_id=1&p_index_id=703115&p_period_id=4"
             f"&p_terms={RK},{fid}&p_term_id={RK}&p_dicIds=67,82&idx=0&p_parent_id=")
        print("prices:", fname)
        nodes = get_json(q)
        save(f"prices_703115_{fid}.json", {"query": API + q, "downloaded": today, "data": nodes})
        rows += rows_from_tree(nodes, API + q, 703115, fid, fname, "city_month")

    # 2. Refinery output by region
    for pid, pname in PRODUCTS.items():
        for seg, term, dic in OUTPUT_SEGMENTS:
            base = (f"GetIndexTreeData?p_measure_id=1&p_index_id=701608&p_period_id=4"
                    f"&p_terms={RK},{term},{pid}&p_term_id={RK}&p_dicIds=68,{dic},1973&idx=0&p_parent_id=")
            print("output:", pname, seg)
            top = get_json(base)                 # national total
            regions = get_json(base + str(RK))   # regions under it
            save(f"output_701608_{pid}_{seg}.json",
                 {"query": API + base, "downloaded": today, "national": top, "regions": regions})
            rows += rows_from_tree(top + regions, API + base, 701608, pid, pname, "region_month_" + seg)

    for r in rows:
        r["download_date"] = today
    cols = list(rows[0].keys())
    with open(HERE / "data_raw.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print("data_raw.csv rows:", len(rows))


if __name__ == "__main__":
    main()
