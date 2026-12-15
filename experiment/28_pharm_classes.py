"""Step 28. Collect the MeSH pharmacological classification of each compound from PubChem.

Why: the pair score only asks "do these two compounds act on the same gene?". The interaction it
misses worst - an opioid plus a benzodiazepine depressing breathing - shares no gene at all, because
the two drugs reach the same organism-level effect through different receptors (validation AUROC
0.37, below chance). A pharmacological CLASS is a different kind of link: morphine and diazepam
share no target, but both are classified as central nervous system depressants.

Source: PubChem PUG-View, heading "MeSH Pharmacological Classification" (NLM MeSH terms).

IMPORTANT, and stated wherever this layer is reported: these are human-curated class labels, and the
answer key's sedation pairs exist because a regulator issued a CLASS warning. Using class labels to
recover class warnings is partly circular, exactly like the enzyme layer. This layer is therefore
collected and evaluated SEPARATELY and is never added to the pair score.

Usage: python experiment/28_pharm_classes.py
"""
from __future__ import annotations

import csv
import json
import re
import time
import urllib.request
from pathlib import Path

from common import DATA, log_provenance

CACHE = Path(__file__).resolve().parents[1] / "cache" / "pubchem_class"
URL = ("https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON"
       "?heading=MeSH+Pharmacological+Classification")
UA = "dm_final_project"


def fetch(cid: int) -> dict | None:
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / f"{cid}.json"
    if p.exists():
        txt = p.read_text(encoding="utf-8")
        return json.loads(txt) if txt.strip() else None
    req = urllib.request.Request(URL.format(cid=cid), headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.loads(r.read().decode("utf-8"))
    except Exception as e:
        if "404" in str(e):
            p.write_text("", encoding="utf-8")      # cache the absence too
            return None
        raise
    finally:
        time.sleep(0.35)
    p.write_text(json.dumps(data), encoding="utf-8")
    return data


def classes_of(doc: dict) -> list[tuple[str, str]]:
    """Return (class_name, description) pairs. PubChem nests them under Information/Name/Value."""
    out, seen = [], set()

    def walk(node):
        if isinstance(node, dict):
            if "Name" in node and isinstance(node.get("Name"), str):
                name = node["Name"].strip()
                desc = ""
                val = node.get("Value", {})
                for s in val.get("StringWithMarkup", []) or []:
                    desc = s.get("String", "")
                    break
                if name and name.lower() not in ("mesh pharmacological classification",) and name not in seen:
                    seen.add(name)
                    out.append((name, desc))
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    walk(doc)
    return out


def main() -> None:
    comp = list(csv.DictReader(open(DATA / "compounds_final.csv", encoding="utf-8-sig")))
    rows, cov = [], []
    for c in comp:
        cid = c.get("pubchem_cid", "").strip()
        got = []
        if cid and cid.isdigit():
            doc = fetch(int(cid))
            got = classes_of(doc) if doc else []
        for name, desc in got:
            rows.append({"compound_id": c["compound_id"], "name": c["name"], "arm": c["arm"],
                         "pubchem_cid": cid, "mesh_class": name,
                         "mesh_description": re.sub(r"\s+", " ", desc)[:300]})
        cov.append({"compound_id": c["compound_id"], "name": c["name"], "arm": c["arm"],
                    "pubchem_cid": cid, "n_classes": len(got),
                    "has_classes": "yes" if got else "no",
                    "classes": "; ".join(n for n, _ in got)})
        print(f"{c['name']:<22} {len(got)} classes")

    out1, out2 = DATA / "compound_mesh_classes.csv", DATA / "compound_mesh_coverage.csv"
    with open(out1, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    with open(out2, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cov[0].keys())); w.writeheader(); w.writerows(cov)

    n_cov = sum(1 for r in cov if r["has_classes"] == "yes")
    by_arm: dict[str, list[int]] = {}
    for r in cov:
        by_arm.setdefault(r["arm"], [0, 0])
        by_arm[r["arm"]][1] += 1
        if r["has_classes"] == "yes":
            by_arm[r["arm"]][0] += 1
    print(f"\ncoverage: {n_cov}/{len(cov)} compounds, {len(rows)} class rows")
    for a, (k, n) in sorted(by_arm.items()):
        print(f"  {a:<13} {k}/{n}")
    log_provenance("28_pharm_classes.py", "PubChem PUG-View (MeSH Pharmacological Classification)",
                   "one request per compound CID", len(rows), str(out1),
                   f"coverage {n_cov}/{len(cov)} compounds")
    print(f"-> {out1}\n-> {out2}")


if __name__ == "__main__":
    main()
