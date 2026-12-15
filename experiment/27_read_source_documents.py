"""Step 27. Download the source documents of the answer key and extract their text.

The answer key cites regulatory documents (FDA labels, a WHO risk assessment, a DailyMed label).
Until now only their URLs were stored; the documents themselves had not been read, and two of the
stored URLs turned out to be dead. The browser cannot extract text from PDFs, so the documents are
fetched here and their text written next to them, to be read and judged by a person.

Downloads go to data/source_documents/ (nothing else is written there). The script only fetches and
extracts; it never edits the answer key - that stays with 26_apply_verified_sources.py.

Usage: python experiment/27_read_source_documents.py [--only fda_label_phenelzine_011909s036]
"""
from __future__ import annotations

import argparse
import csv
import re
import time
import urllib.request
from pathlib import Path

from common import DATA, log_provenance

OUT = DATA / "source_documents"
UA = "dm_final_project"     # generic client id; no personal data is sent

# Phrases worth locating in each document, so the person reading knows where to look.
PROBES = {
    "who_pbo_gra_itn": ["cytochrome", "P450", "synergist", "monooxygenase", "esterase", "mixed function"],
    "fda_label_phenelzine_011909s036": ["serotonin", "contraindicat", "selective serotonin", "hypertensive"],
    "fda_label_017058s028": ["QT", "prolong", "torsade", "contraindicat"],
    "fda_label_005010s055": ["serotonin", "contraindicat", "hypertensive", "meperidine"],
    "fda_label_021303s032": ["serotonin", "contraindicat", "hypertensive", "monoamine oxidase"],
    "fda_label_021436s030_etc": ["CYP2D6", "inhibitor", "exposure", "AUC"],
    "fda_label_021436s048": ["CYP2D6", "inhibitor", "exposure", "AUC"],
    "springer_s00213_006_0576_z": ["MDMA", "citalopram", "paroxetine", "serotonin"],
    "dailymed_phenobarbital": ["CNS depress", "benzodiazep", "additive", "alcohol"],
}


def fetch(url: str, dest: Path) -> int:
    if dest.exists() and dest.stat().st_size > 0:
        return dest.stat().st_size
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = r.read()
    dest.write_bytes(data)
    time.sleep(0.6)
    return len(data)


def pdf_text(path: Path) -> str:
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    return "\n".join((p.extract_text() or "") for p in reader.pages)


def html_text(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="replace")
    raw = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw)
    raw = re.sub(r"(?s)<[^>]+>", " ", raw)
    raw = (raw.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<")
              .replace("&gt;", ">").replace("&#39;", "'").replace("&quot;", '"'))
    return re.sub(r"[ \t]+", " ", raw)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", default=str(DATA / "known_interaction_documents.csv"))
    ap.add_argument("--only", default="")
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(args.docs, encoding="utf-8-sig")))
    todo = [r for r in rows if r["url"].startswith("http")
            and (not args.only or r["document_id"] == args.only)]

    for r in todo:
        did, url = r["document_id"], r["url"]
        if "pubmed.ncbi" in url or "fda.gov/drugs/" in url:
            continue                      # already read in the browser, or a bibliographic record
        ext = ".pdf" if url.lower().split("?")[0].endswith(".pdf") else ".html"
        dest = OUT / (did + ext)
        try:
            n = fetch(url, dest)
        except Exception as e:
            print(f"[fail] {did}: {e}")
            continue
        try:
            txt = pdf_text(dest) if ext == ".pdf" else html_text(dest)
        except Exception as e:
            print(f"[fail-extract] {did}: {e}")
            continue
        tpath = OUT / (did + ".txt")
        tpath.write_text(txt, encoding="utf-8")
        low = txt.lower()
        found = [p for p in PROBES.get(did, []) if p.lower() in low]
        print(f"[ok] {did}: {n/1024:.0f} KB, {len(txt)} chars of text, probes found: {found or 'NONE'}")
        log_provenance("27_read_source_documents.py", "source document", url, len(txt), str(tpath),
                       f"downloaded with the user's permission on 2026-12-14")

    print(f"-> {OUT}")


if __name__ == "__main__":
    main()
