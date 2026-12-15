"""Build data/profiles.csv (core evidence) for the final compound list from ChEMBL + PubChem BioAssay.
ChEMBL      : human single-protein targets with pChEMBL >= --min-pchembl (default 5 = 10 uM), cached activity pages from 00b.
PubChem     : target genes marked 'Active' in BioAssay summaries; potency <= --max-um uM -> tier 1, no potency value -> tier 2,
              > --max-um dropped; species from NCBI Gene (00h); human / mouse / rat kept.
Rows follow data/README.md (profiles.csv schema). Re-running is idempotent (cached API responses).
"""
import argparse, datetime as dt, json, re, time
from collections import Counter, defaultdict
from pathlib import Path
import pandas as pd, requests
from common import log_provenance, norm_symbol

ap = argparse.ArgumentParser()
ap.add_argument("--compounds", default="data/compounds_final.csv")
ap.add_argument("--cache", default="cache/availability")
ap.add_argument("--genemap", default="data/geneid_species_map.csv")
ap.add_argument("--max-um", type=float, default=10.0, help="PubChem potency cut-off in uM (tier 1 if <=)")
ap.add_argument("--min-pchembl", type=float, default=5.0)
ap.add_argument("--output", default="data/profiles.csv")
a = ap.parse_args()
C = Path(a.cache)
TAX = {"9606": "Homo sapiens", "10090": "Mus musculus", "10116": "Rattus norvegicus"}
comp = pd.read_csv(a.compounds)

def fdate(f): return dt.date.fromtimestamp(f.stat().st_mtime).isoformat()

# ---------- ChEMBL
per_target = defaultdict(dict)  # cid -> target -> [max_pchembl, n, date]
for _, r in comp.iterrows():
    for f in sorted(C.glob(f"chembl_act_{r.pubchem_cid}_*.json")):
        for x in json.loads(f.read_text(encoding="utf-8")).get("activities", []):
            t, p = x.get("target_chembl_id"), x.get("pchembl_value")
            if x.get("target_organism") != "Homo sapiens" or not t or p is None: continue
            p = float(p)
            if p < a.min_pchembl: continue
            e = per_target[r.pubchem_cid].setdefault(t, [0.0, 0, fdate(f)])
            e[0] = max(e[0], p); e[1] += 1
all_t = sorted({t for d in per_target.values() for t in d})
tmap_f = Path("data/chembl_target_genes.csv")
tmap = pd.read_csv(tmap_f, dtype=str) if tmap_f.exists() else pd.DataFrame(columns=["target_chembl_id", "symbol", "target_type", "pref_name"])
todo = [t for t in all_t if t not in set(tmap.target_chembl_id)]
print(len(all_t), "ChEMBL targets with pChEMBL>=", a.min_pchembl, "|", len(todo), "to map to gene symbols")
rows = []
for i in range(0, len(todo), 50):
    ch = todo[i:i + 50]
    for k in range(3):
        try:
            r = requests.get("https://www.ebi.ac.uk/chembl/api/data/target.json", params={"target_chembl_id__in": ",".join(ch), "limit": 100},
                             headers={"User-Agent": "dm_final_project"}, timeout=90)
            js = r.json(); break
        except Exception:
            time.sleep(3 * (k + 1)); js = None
    if js is None: raise SystemExit("ChEMBL target lookup failed")
    got = {x["target_chembl_id"]: x for x in js.get("targets", [])}
    for t in ch:
        x = got.get(t, {}); sym = ""
        for comp_ in x.get("target_components", []):
            for s in comp_.get("target_component_synonyms", []):
                if s.get("syn_type") == "GENE_SYMBOL": sym = s["component_synonym"]; break
            if sym: break
        rows.append(dict(target_chembl_id=t, symbol=sym, target_type=x.get("target_type", ""), pref_name=x.get("pref_name", "")))
    time.sleep(0.3)
tmap = pd.concat([tmap, pd.DataFrame(rows)], ignore_index=True).drop_duplicates("target_chembl_id")
tmap.to_csv(tmap_f, index=False, encoding="utf-8-sig")
sym_of = dict(zip(tmap.target_chembl_id, tmap.symbol.fillna("")))
type_of = dict(zip(tmap.target_chembl_id, tmap.target_type.fillna("")))

out = []
for _, r in comp.iterrows():
    for t, (p, n, d) in per_target[r.pubchem_cid].items():
        s = sym_of.get(t, "")
        if not s or type_of.get(t) not in ("SINGLE PROTEIN", "PROTEIN COMPLEX", "PROTEIN FAMILY", "SELECTIVITY GROUP"): continue
        out.append(dict(compound_id=r.compound_id, entity_type="gene", entity_id=norm_symbol(s), entity_symbol=s, relation="bioactivity_pchembl>=%g" % a.min_pchembl,
                        source_db="ChEMBL", evidence_type="measured bioactivity (n=%d records)" % n, evidence_tier=1, species="Homo sapiens", value=round(p, 2), retrieval_date=d))
n_chembl = len(out)

# ---------- PubChem BioAssay
# Active outcome + potency (Activity Value [uM]): <= --max-um -> tier 1 (like ChEMBL pChEMBL>=5);
# Active without any potency value -> tier 2 (HTS-style call, possible cytotoxic-burst artefact, Judson 2016); > --max-um -> dropped.
gm = pd.read_csv(a.genemap, dtype=str).fillna("")
info = {g: (s, TAX.get(t)) for g, s, t in zip(gm.gene_id, gm.symbol, gm.taxid) if TAX.get(t)}
n_drop = 0
for _, r in comp.iterrows():
    f = C / f"pc_assay_{r.pubchem_cid}.json"
    if not f.exists(): continue
    tb = json.loads(f.read_text(encoding="utf-8")).get("Table")
    if not tb: continue
    cols = tb["Columns"]["Column"]; gi, oi, vi = cols.index("Target GeneID"), cols.index("Activity Outcome"), cols.index("Activity Value [uM]")
    n_act, vals = Counter(), defaultdict(list)
    for row in tb["Row"]:
        c = row["Cell"]
        if c[oi] == "Active" and c[gi]:
            try: v = float(c[vi])
            except (ValueError, TypeError): v = None
            for g in re.split(r"[;,|\s]+", str(c[gi])):
                if g in info:
                    n_act[g] += 1
                    if v is not None: vals[g].append(v)
    for g, n in n_act.items():
        s, sp = info[g]
        if vals[g]:
            mn = min(vals[g])
            if mn > a.max_um: n_drop += 1; continue
            tier, rel, ev, val = 1, "bioassay_potency<=%gum" % a.max_um, "assay Active, min potency %.3g uM (n=%d assays)" % (mn, n), round(mn, 4)
        else:
            tier, rel, ev, val = 2, "active_in_bioassay_no_potency", "assay Active, no potency value (n=%d assays)" % n, n
        out.append(dict(compound_id=r.compound_id, entity_type="gene", entity_id=norm_symbol(s), entity_symbol=s, relation=rel,
                        source_db="PubChem BioAssay", evidence_type=ev, evidence_tier=tier, species=sp, value=val, retrieval_date=fdate(f)))
print("PubChem gene calls dropped (active but potency >", a.max_um, "uM):", n_drop)
df = pd.DataFrame(out)
df.to_csv(a.output, index=False, encoding="utf-8-sig")
log_provenance("10_collect_profiles.py", "ChEMBL activity+target; PubChem assaysummary; NCBI Gene (species)", f"pchembl>={a.min_pchembl}; species 9606/10090/10116", len(df), a.output)
print("ChEMBL rows", n_chembl, "| PubChem rows", len(df) - n_chembl, "| total", len(df))
