"""Build data.js for the Splitter L2 High Loss dashboard from the daily Excel export.

Usage: python3 tools/build_data.py <Splitter_L2_High_Loss_DDMMYYYY.xlsx> [out=data.js]
Rows are de-duplicated by SPT2 (the export repeats every splitter twice).
"""
import json, sys
import pandas as pd

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else "data.js"
df = pd.read_excel(src)
raw = len(df)
df = df.drop_duplicates("SPT2").reset_index(drop=True)
df["Gpon"] = df["Gpon"].astype(str).str.lstrip("'")
df["SFPType"] = df["SFPType"].fillna("unknown")
df["SPT2 Alias"] = df["SPT2 Alias"].fillna("")
stamp = pd.to_datetime(df["Stamp"]).max().strftime("%Y-%m-%d")

zones = sorted(df.ZONE.unique())
areas = df[["ZONE", "PROVINCE", "AMPHUR"]].drop_duplicates().sort_values(["ZONE", "PROVINCE", "AMPHUR"]).values.tolist()
aidx = {tuple(a): i for i, a in enumerate(areas)}
sites = df[["SITE_NAME_TH", "NodeName", "SITE_CODE"]].drop_duplicates().values.tolist()
sidx = {tuple(s): i for i, s in enumerate(sites)}
rows = [
    [aidx[(r.ZONE, r.PROVINCE, r.AMPHUR)], sidx[(r.SITE_NAME_TH, r.NodeName, r.SITE_CODE)],
     r.Gpon, r.SFPType, r.SPT2, r["SPT2 Alias"], int(r.RxLow), int(r.Total)]
    for _, r in df.iterrows()
]
data = {"stamp": stamp, "raw": raw, "areas": areas, "sites": sites, "rows": rows}
js = "window.SPL_DATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c") + ";\n"
open(out, "w", encoding="utf-8").write(js)
print(f"{out}: {len(rows)} splitters (raw {raw}), {len(areas)} amphur, {len(sites)} sites, stamp {stamp}, {len(js)//1024} KB")
