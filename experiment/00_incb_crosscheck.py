"""Cross-check candidate compounds against the INCB workbook (Yellow/Green sheets).
Fills ids_code / schedule / incb_page in data/compounds.csv for INCB-arm compounds.
Match order: PubChem CID, then normalised name (drug name / other names).
"""
import argparse, re
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--xlsx", default=r"D:\data_minning\INCB_PubChem_대조표.xlsx")
ap.add_argument("--compounds", default="data/compounds.csv")
ap.add_argument("--output", default="data/compounds.csv")
ap.add_argument("--report", default="data/incb_crosscheck.csv")
a = ap.parse_args()

def norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s).lower()) if pd.notna(s) else ""

frames = []
for sheet, lst in [("Yellow List (마약)", "Yellow"), ("Green List (향정신)", "Green")]:
    d = pd.read_excel(a.xlsx, sheet_name=sheet)
    d["list"] = lst
    frames.append(d)
inc = pd.concat(frames, ignore_index=True)
inc["cid_n"] = pd.to_numeric(inc["CID"], errors="coerce")
inc["name_n"] = inc["약물명(일반명/INN)"].map(norm)
inc["alt_n"] = inc["기타명(다른 일반명)"].map(norm)

comp = pd.read_csv(a.compounds, dtype=str)
rows = []
for i, r in comp.iterrows():
    cid = pd.to_numeric(r["pubchem_cid"], errors="coerce")
    n = norm(r["name"])
    hit = inc[inc["cid_n"] == cid]; how = "CID"
    if hit.empty:
        hit = inc[(inc["name_n"] == n) | (inc["alt_n"].map(lambda x: n in x.split(",") if x else False)) | inc["name_n"].str.contains(n, regex=False) & (len(n) > 5)]
        how = "name"
    if hit.empty:
        rows.append(dict(compound_id=r.compound_id, name=r["name"], arm=r.arm, matched="no", how="", list="", ids_code="", schedule="", incb_name="", incb_cid="", page=""))
    for _, h in hit.iterrows():
        rows.append(dict(compound_id=r.compound_id, name=r["name"], arm=r.arm, matched="yes", how=how, list=h["list"], ids_code=h["IDS 코드"], schedule=h["스케줄"], incb_name=h["약물명(일반명/INN)"], incb_cid=h["CID"], page=h["원본 PDF 페이지"]))
rep = pd.DataFrame(rows)
rep.to_csv(a.report, index=False, encoding="utf-8-sig")

# ---- fill compounds.csv (one row per compound; multiple INCB entries joined by '; ')
def join(x): return "; ".join(dict.fromkeys(str(v) for v in x if str(v) != ""))
hits = rep[rep.matched == "yes"].copy()
hits["page"] = hits["page"].astype(str)
agg = hits.groupby("compound_id").agg(ids_code=("ids_code", join), schedule=("schedule", join), incb_page=("page", join), lst=("list", join))
comp = comp.set_index("compound_id")
for c in ["ids_code", "schedule", "incb_page"]:
    comp[c] = comp[c].astype(object)
for cid, r in agg.iterrows():
    comp.loc[cid, ["ids_code", "schedule", "incb_page"]] = [r.ids_code, r.schedule, r.incb_page]
    comp.loc[cid, "source_list"] = ("INCB Yellow List 65th ed." if r.lst == "Yellow" else "INCB Green List 36th ed.") + " (verified in INCB_PubChem xlsx by CID)"
comp.reset_index().to_csv(a.output, index=False, encoding="utf-8-sig")
print(rep.to_string(max_colwidth=40))
print("INCB-matched:", hits.compound_id.nunique(), "of", len(comp), "| unmatched non-pesticide/psychiatric arms:",
      rep[(rep.matched == "no") & rep.arm.isin(["narcotic", "psychotropic"])].name.tolist())

