"""Step 25. Find candidate PRIMARY sources for every pair in data/known_interactions.csv.

Why: the answer key used by experiment/06 carries sources that were never checked against the
literature itself - 38 of 60 rows rest on a class-level document (an FDA boxed warning, a drug
label), 7 on a secondary WHO document and 4 on nothing at all. A validation run is only as good
as its answer key, so each pair needs a source that names the two drugs, or an explicit record
that no such source was found.

What this script does: for each pair it asks PubMed (E-utilities, no key needed) for papers that
name BOTH drugs, and writes every candidate with its full bibliographic record and abstract snippet
to data/known_interaction_source_candidates.csv.

What this script does NOT do: it does not set verification_status. A title match is not evidence.
The candidates are read by hand and the decision is written back by 26_apply_verified_sources.py,
so that every status change in the answer key is traceable to a PMID that a person looked at.

Usage: python experiment/25_verify_known_sources.py [--limit 0]
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

from common import DATA, log_provenance

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
TOOL = "dm_final_project"          # generic client id on purpose; no personal data is sent
CACHE = Path(__file__).resolve().parents[1] / "cache" / "pubmed"

# Interaction wording differs by mechanism; a pair gets one query per template, best first.
TEMPLATES = [
    '("{a}"[tiab] AND "{b}"[tiab]) AND (interaction[tiab] OR combination[tiab] OR combined[tiab] '
    'OR concomitant[tiab] OR coadministration[tiab] OR co-administration[tiab] OR pretreatment[tiab])',
    '"{a}"[tiab] AND "{b}"[tiab]',
]


def fetch(url: str, key: str) -> str:
    CACHE.mkdir(parents=True, exist_ok=True)
    p = CACHE / (re.sub(r"[^A-Za-z0-9_.-]", "_", key)[:150] + ".txt")
    if p.exists():
        return p.read_text(encoding="utf-8")
    req = urllib.request.Request(url, headers={"User-Agent": TOOL})
    with urllib.request.urlopen(req, timeout=60) as r:
        txt = r.read().decode("utf-8", "replace")
    p.write_text(txt, encoding="utf-8")
    time.sleep(0.4)                # stay well under the 3 requests/second limit
    return txt


def esearch(term: str, n: int = 6) -> list[str]:
    url = (f"{EUTILS}/esearch.fcgi?db=pubmed&retmode=json&tool={TOOL}&retmax={n}&sort=relevance"
           f"&term={urllib.parse.quote(term)}")
    try:
        return json.loads(fetch(url, "s_" + term))["esearchresult"].get("idlist", [])
    except Exception:
        return []


def esummary(pmids: list[str]) -> dict:
    if not pmids:
        return {}
    url = f"{EUTILS}/esummary.fcgi?db=pubmed&retmode=json&tool={TOOL}&id={','.join(pmids)}"
    try:
        return json.loads(fetch(url, "m_" + "_".join(pmids)))["result"]
    except Exception:
        return {}


def abstract(pmid: str) -> str:
    url = f"{EUTILS}/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&tool={TOOL}&id={pmid}"
    try:
        txt = fetch(url, "a_" + pmid)
    except Exception:
        return ""
    return re.sub(r"\s+", " ", txt).strip()


def citation(r: dict) -> str:
    au = ", ".join(a["name"] for a in r.get("authors", [])[:6])
    if len(r.get("authors", [])) > 6:
        au += " et al."
    bits = [au, r.get("title", "").rstrip("."), r.get("source", ""),
            str(r.get("pubdate", ""))[:4]]
    vol = r.get("volume", "")
    if vol:
        bits.append(f"{vol}({r.get('issue', '')}):{r.get('pages', '')}" if r.get("issue") else
                    f"{vol}:{r.get('pages', '')}")
    return ". ".join(b for b in bits if b)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--known", default=str(DATA / "known_interactions.csv"))
    ap.add_argument("--out", default=str(DATA / "known_interaction_source_candidates.csv"))
    ap.add_argument("--limit", type=int, default=0, help="0 = all rows")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.known, encoding="utf-8-sig")))
    if args.limit:
        rows = rows[: args.limit]

    out = []
    for i, r in enumerate(rows, 1):
        a, b = r["name_a"], r["name_b"]
        hits: list[str] = []
        used = ""
        for t in TEMPLATES:
            hits = esearch(t.format(a=a, b=b))
            if hits:
                used = t.format(a=a, b=b)
                break
        summ = esummary(hits)
        if not hits:
            out.append({"name_a": a, "name_b": b, "category": r["category"],
                        "mechanism": r["mechanism"], "current_status": r["verification_status"],
                        "query": t.format(a=a, b=b), "pmid": "", "citation": "",
                        "title": "", "journal": "", "year": "", "pubtypes": "",
                        "names_in_abstract": "", "abstract_snippet": "NO PUBMED HIT"})
        for pid in hits:
            s = summ.get(pid, {})
            ab = abstract(pid)
            low = ab.lower()
            both = ("both" if a.lower() in low and b.lower() in low else
                    "one" if a.lower() in low or b.lower() in low else "neither")
            out.append({
                "name_a": a, "name_b": b, "category": r["category"], "mechanism": r["mechanism"],
                "current_status": r["verification_status"], "query": used, "pmid": pid,
                "citation": citation(s), "title": s.get("title", ""), "journal": s.get("source", ""),
                "year": str(s.get("pubdate", ""))[:4],
                "pubtypes": "; ".join(s.get("pubtype", [])),
                "names_in_abstract": both,
                "abstract_snippet": ab[:600]})
        print(f"[{i}/{len(rows)}] {a} + {b}: {len(hits)} hits")

    cols = list(out[0].keys())
    with open(args.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    log_provenance("25_verify_known_sources.py", "PubMed E-utilities",
                   "esearch/esummary/efetch per known pair", len(out), args.out,
                   "candidate primary sources; statuses are NOT set here")
    print(f"-> {args.out}  ({len(out)} candidate rows for {len(rows)} pairs)")


if __name__ == "__main__":
    main()
