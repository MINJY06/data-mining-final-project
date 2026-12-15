"""Direction of effect for the shared genes of the top candidate pairs.

Why
---
`profiles.csv` records only that a compound is ACTIVE at a gene, never whether
it switches that gene's product ON or OFF. Section 13 showed what that costs:
four AOP candidates were rejected because the direction was the opposite of
what the pathway required (the morphine / naloxone problem).

Rebuilding the whole pipeline with direction is out of scope. This script does
the cheap, targeted version the report actually needs: for the top cross-class
robust pairs only, look up the direction of each compound on each gene they
share, and say whether the two compounds push that gene the SAME way
(effects may add) or OPPOSITE ways (they may cancel).

Sources, strongest first
------------------------
1. ChEMBL `mechanism` endpoint - expert-curated action_type (AGONIST,
   ANTAGONIST, INHIBITOR, ...) for a drug's established mechanism. No API key.
2. PubChem assay mode - whether the Active calls for that gene came from
   assays whose name says "agonists of..." or "antagonists of...". Weaker:
   it is a screening readout, not a curated mechanism, and antagonist-mode
   actives are the ones prone to cytotoxicity artefacts (Judson 2016).
Anything unresolved is reported as unknown; nothing is guessed from the
compound class.

Outputs
-------
data/pair_direction_gene.csv   one row per (pair, shared gene, compound)
data/pair_direction_summary.csv one row per pair
"""

import csv
import io
import json
import re
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, RES = ROOT / "data", ROOT / "experiment" / "results"
CACHE = ROOT / "cache" / "direction"
CACHE.mkdir(parents=True, exist_ok=True)
UNIPROT_CACHE = ROOT / "cache" / "aopwiki"       # reuse uniprot_*.json from script 22

UA = "dm_final_project"
TOP_N = 12

# ChEMBL preferred names where our label differs.
CHEMBL_NAME = {
    "LSD (lysergide)": "LYSERGIDE",
    "MDA (tenamfetamine)": "TENAMFETAMINE",
    "mdma": "MIDOMAFETAMINE",
    "GHB": "SODIUM OXYBATE",
    "pethidine": "PETHIDINE",
    "dmt": "DIMETHYLTRYPTAMINE",
    "2c-b": "2C-B",
    "pma": "4-METHOXYAMPHETAMINE",
}

AGONIST = {"AGONIST", "PARTIAL AGONIST", "POSITIVE ALLOSTERIC MODULATOR",
           "POSITIVE MODULATOR", "ACTIVATOR", "OPENER"}
ANTAGONIST = {"ANTAGONIST", "INHIBITOR", "BLOCKER", "NEGATIVE ALLOSTERIC MODULATOR",
              "NEGATIVE MODULATOR", "INVERSE AGONIST", "DISRUPTOR"}
# Third category. A binary activates/blocks label cannot express what MDMA or amphetamine do at a
# monoamine transporter: they are carried BY the transporter and reverse it, so a blocker of that
# transporter STOPS them instead of adding to them. Three human studies of SSRI + MDMA show exactly
# that (PMID 10731626, 11106307, 17890444). Until this release these rows were discarded as "other",
# which is why RELEASING AGENT was the single most common ChEMBL action type in our own cache and
# still produced "unknown".
RELEASER = {"RELEASING AGENT", "SUBSTRATE"}


def fetch(url, cache_name):
    cf = CACHE / cache_name
    if cf.exists():
        return json.loads(cf.read_text(encoding="utf-8"))
    rq = urllib.request.Request(url, headers={"User-Agent": UA,
                                              "Accept": "application/json"})
    with urllib.request.urlopen(rq, timeout=90) as r:
        body = r.read().decode("utf-8")
    cf.write_text(body, encoding="utf-8")
    time.sleep(0.35)
    return json.loads(body)


def simplify(action):
    a = (action or "").upper().strip()
    if a in AGONIST:
        return "activates"
    if a in ANTAGONIST:
        return "blocks"
    if a in RELEASER:
        return "releases"
    return "other" if a else ""


DIRECTIONS = ("activates", "blocks", "releases")

# How two resolved directions on the SAME gene combine. Stated explicitly rather than inferred, and
# the one non-obvious entry is evidenced: releaser + blocker is antagonism, not addition, because the
# blocker prevents the releaser from being transported (the SSRI + MDMA studies cited above).
PAIR_RULE = {
    ("activates", "activates"): "same direction",
    ("blocks", "blocks"): "same direction",
    ("releases", "releases"): "same direction",
    ("activates", "blocks"): "OPPOSITE",
    ("blocks", "releases"): "OPPOSITE",
    # a releaser raises the transmitter while an agonist acts on a receptor: not the same axis,
    # so this is NOT counted as agreement in either direction.
    ("activates", "releases"): "unclear (different axes)",
}


def combine(da, db):
    return PAIR_RULE.get((da, db)) or PAIR_RULE.get((db, da)) or "unknown"


# ----------------------------------------------------------- ChEMBL
def chembl_id(name):
    q = urllib.parse.quote(CHEMBL_NAME.get(name, name).upper())
    slug = re.sub(r"[^a-z0-9]", "_", name.lower())
    try:
        j = fetch(f"https://www.ebi.ac.uk/chembl/api/data/molecule?pref_name__iexact={q}"
                  f"&format=json&limit=5", f"chembl_mol_{slug}.json")
    except Exception:                                 # noqa: BLE001
        return None
    for m in j.get("molecules") or []:
        return m.get("molecule_chembl_id")
    return None


def chembl_target_genes(tid):
    try:
        j = fetch(f"https://www.ebi.ac.uk/chembl/api/data/target/{tid}?format=json",
                  f"chembl_tgt_{tid}.json")
    except Exception:                                 # noqa: BLE001
        return set()
    out = set()
    for c in j.get("target_components") or []:
        for s in c.get("target_component_synonyms") or []:
            if s.get("syn_type") == "GENE_SYMBOL":
                out.add(s.get("component_synonym"))
    return out


def chembl_directions(name):
    """gene -> (direction, action_type, mechanism text)"""
    cid = chembl_id(name)
    if not cid:
        return {}
    # Mechanism rows hang off either the molecule or its parent, depending on
    # the entry, so both fields are queried and merged.
    ms = []
    for field in ("molecule_chembl_id", "parent_molecule_chembl_id"):
        try:
            j = fetch(f"https://www.ebi.ac.uk/chembl/api/data/mechanism?"
                      f"{field}={cid}&format=json&limit=50",
                      f"chembl_mech_{field}_{cid}.json")
        except Exception:                             # noqa: BLE001
            continue
        ms.extend(j.get("mechanisms") or [])
    out = {}
    for m in ms:
        tid, act = m.get("target_chembl_id"), m.get("action_type")
        if not tid:
            continue
        for g in chembl_target_genes(tid):
            out[g] = (simplify(act), act or "", m.get("mechanism_of_action") or "")
    return out


# ----------------------------------------------------------- PubChem
def uniprot_symbol(acc):
    cf = UNIPROT_CACHE / f"uniprot_{acc}.json"
    try:
        if cf.exists():
            j = json.loads(cf.read_text(encoding="utf-8"))
        else:
            j = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json?fields=gene_primary",
                      f"uniprot_{acc}.json")
        for g in j.get("genes") or []:
            nm = (g.get("geneName") or {}).get("value")
            if nm:
                return nm
    except Exception:                                 # noqa: BLE001
        pass
    return None


def pubchem_modes(cid):
    """gene -> Counter-ish dict of assay modes among ACTIVE calls."""
    try:
        j = fetch(f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}"
                  f"/assaysummary/JSON", f"pubchem_{cid}.json")
    except Exception:                                 # noqa: BLE001
        return {}
    tbl = j.get("Table") or {}
    cols = (tbl.get("Columns") or {}).get("Column") or []
    try:
        i_out = cols.index("Activity Outcome")
        i_acc = cols.index("Target Accession")
        i_nm = cols.index("Assay Name")
    except ValueError:
        return {}
    out = defaultdict(lambda: defaultdict(int))
    for row in tbl.get("Row") or []:
        c = row["Cell"]
        if str(c[i_out]) != "Active":
            continue
        acc = str(c[i_acc] or "").split(".")[0]
        if not acc:
            continue
        nmv = str(c[i_nm] or "").lower()
        # Keyword list widened in this release. Order matters: "inverse agonist" and
        # "negative allosteric" must be read as blocking before the bare "agonist" test fires.
        if any(k in nmv for k in ("inverse agonist", "negative allosteric", "antagonis",
                                  "inhibitor", "inhibition of", "blocker", "blockade",
                                  "uptake inhibit", "reuptake inhibit")):
            mode = "blocks"
        elif any(k in nmv for k in ("positive allosteric", "agonis", "activator", "activation of",
                                    "potentiator", "stimulation of")):
            mode = "activates"
        elif any(k in nmv for k in ("releasing agent", "release of", "substrate of",
                                    "transporter substrate")):
            mode = "releases"
        else:
            continue
        sym = uniprot_symbol(acc)
        if sym:
            out[sym][mode] += 1
    return {g: dict(v) for g, v in out.items()}


def main():
    final = list(csv.DictReader(io.open(DATA / "compounds_final.csv",
                                        encoding="utf-8-sig")))
    name = {r["compound_id"]: r["name"] for r in final}
    arm = {r["compound_id"]: r["arm"] for r in final}
    cid_of = {r["name"]: r["pubchem_cid"] for r in final}

    pairs = []
    for r in csv.DictReader(io.open(RES / "pair_scores_human.csv", encoding="utf-8-sig")):
        if r.get("robust", "").strip().lower() not in ("true", "1"):
            continue
        a, b = r["compound_a"], r["compound_b"]
        if arm.get(a) == arm.get(b):
            continue
        pairs.append((float(r["score"]), a, b))
    pairs.sort(reverse=True)
    pairs = pairs[:TOP_N]

    shared = defaultdict(list)
    for r in csv.DictReader(io.open(RES / "shared_entities_human.csv",
                                    encoding="utf-8-sig")):
        if (r.get("level") or "").strip() == "target":
            shared[(r["compound_a"], r["compound_b"])].append(r["entity"])

    comps = sorted({c for _, a, b in pairs for c in (a, b)})
    print(f"compounds to resolve: {len(comps)}")
    chem, pub = {}, {}
    for c in comps:
        n = name[c]
        chem[c] = chembl_directions(n)
        pub[c] = pubchem_modes(cid_of[n])
        print(f"  {n:<22} ChEMBL mechanisms {len(chem[c]):>2} | PubChem genes with mode {len(pub[c]):>3}")

    # Tier 0: hand-curated directions, every row carrying a verbatim quote from a document we hold
    # (data/direction_curated.csv). Added because the curated ChEMBL mechanism table only covers a
    # drug's approved indications, so receptor directions that are stated plainly in an FDA label
    # were being reported as unknown. Nothing is entered here from memory or from a drug's class:
    # if a quote could not be pulled from a document in hand, the cell stays unknown.
    cur = {}
    cpath = DATA / "direction_curated.csv"
    if cpath.exists():
        for r in csv.DictReader(io.open(cpath, encoding="utf-8-sig")):
            if r["direction"].strip() in DIRECTIONS:
                cur[(r["compound"].strip(), r["gene"].strip())] = (r["direction"].strip(),
                                                                   r["source"].strip())
        print(f"curated directions loaded: {len(cur)}")

    def direction(cid_, gene):
        c = cur.get((name[cid_], gene))
        if c:
            return c[0], "curated (document quote)", c[1]
        d = chem[cid_].get(gene)
        if d and d[0] in DIRECTIONS:
            return d[0], "ChEMBL mechanism", d[1]
        m = pub[cid_].get(gene) or {}
        if m:
            if len(m) == 1:
                k = next(iter(m))
                return k, "PubChem assay mode", f"{m[k]} active call(s)"
            top = max(m, key=m.get)
            return f"mixed ({top} leading)", "PubChem assay mode", str(m)
        return "unknown", "", ""

    gene_rows, summary = [], []
    for score, a, b in pairs:
        genes = shared.get((a, b)) or shared.get((b, a)) or []
        same = opp = unk = 0
        for g in sorted(genes):
            da, sa, na = direction(a, g)
            db, sb, nb = direction(b, g)
            if da in DIRECTIONS and db in DIRECTIONS:
                verdict = combine(da, db)
                same += verdict == "same direction"
                opp += verdict == "OPPOSITE"
                unk += verdict not in ("same direction", "OPPOSITE")
            else:
                verdict = "unknown"
                unk += 1
            gene_rows.append({
                "pair": f"{name[a]} + {name[b]}", "gene": g,
                "direction_a": da, "source_a": sa, "detail_a": na,
                "direction_b": db, "source_b": sb, "detail_b": nb,
                "verdict": verdict,
            })
        summary.append({
            "pair": f"{name[a]} + {name[b]}", "arm_a": arm[a], "arm_b": arm[b],
            "score": round(score, 3), "n_shared_genes": len(genes),
            "same_direction": same, "opposite": opp, "unknown": unk,
            "interpretation": ("effects may add" if same and not opp else
                               "may partly cancel" if opp and not same else
                               "mixed" if same and opp else "cannot tell"),
        })

    def write(fn, rows, cols):
        with io.open(DATA / fn, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
        print(f"wrote {fn}: {len(rows)} rows")

    write("pair_direction_gene.csv", gene_rows,
          ["pair", "gene", "direction_a", "source_a", "detail_a",
           "direction_b", "source_b", "detail_b", "verdict"])
    write("pair_direction_summary.csv", summary,
          ["pair", "arm_a", "arm_b", "score", "n_shared_genes", "same_direction",
           "opposite", "unknown", "interpretation"])

    print()
    for s in summary:
        print(f"{s['pair']:<34} genes={s['n_shared_genes']:>2} "
              f"same={s['same_direction']:>2} opposite={s['opposite']:>2} "
              f"unknown={s['unknown']:>2}  {s['interpretation']}")


if __name__ == "__main__":
    main()
