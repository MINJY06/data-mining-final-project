"""Step 1. Look up PubChem CIDs for a list of compound names (PUG REST).

Input CSV needs a `name` column; optional: source_list, ids_code, schedule, incb_page, cid_override, notes.
Use full chemical names for abbreviations (DMA / DOC / PMA return the wrong compound otherwise).

A single unique CID => cid_status=confirmed (still verify against the INCB chemical name!).
Several CIDs        => ambiguous.   None => unmatched ("No match" is NOT proof of non-registration).

Usage: python experiment/01_pubchem_lookup.py --input my_names.csv --output data/compounds.csv
"""
from __future__ import annotations

import argparse
import datetime as dt
import time
from urllib.parse import quote

import pandas as pd
import requests

from common import DATA, log_provenance

BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
COLS = ["compound_id", "name", "arm", "priority", "source_list", "ids_code", "schedule", "incb_page",
        "pubchem_cid", "cid_status", "query_date", "why_included", "notes"]


def cids_for_name(name: str) -> list[int]:
    r = requests.get(f"{BASE}/compound/name/{quote(name)}/cids/JSON", timeout=30)
    if r.status_code == 404:
        return []
    r.raise_for_status()
    return r.json().get("IdentifierList", {}).get("CID", [])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", default=str(DATA / "compounds.csv"))
    ap.add_argument("--sleep", type=float, default=0.3, help="PubChem asks for <= 5 requests/second")
    args = ap.parse_args()

    src = pd.read_csv(args.input)
    today = dt.date.today().isoformat()
    rows = []
    for i, r in src.iterrows():
        name = str(r["name"]).strip()
        override = r.get("cid_override")
        if pd.notna(override):
            cids = [int(override)]
        else:
            try:
                cids = cids_for_name(name)
            except requests.RequestException as e:  # keep going; record the failure
                print(f"[warn] {name}: {e}")
                cids = []
            time.sleep(args.sleep)
        status = "confirmed" if len(cids) == 1 else ("ambiguous" if len(cids) > 1 else "unmatched")
        rows.append({
            "compound_id": f"C{i + 1:03d}",
            "name": name,
            "arm": r.get("arm", ""),
            "priority": r.get("priority", ""),
            "why_included": r.get("why_included", ""),
            "source_list": r.get("source_list", ""),
            "ids_code": r.get("ids_code", ""),
            "schedule": r.get("schedule", ""),
            "incb_page": r.get("incb_page", ""),
            "pubchem_cid": cids[0] if len(cids) == 1 else ";".join(map(str, cids[:5])),
            "cid_status": status,
            "query_date": today,
            "notes": r.get("notes", ""),
        })
        print(f"{name}: {status} {cids[:3]}")

    pd.DataFrame(rows, columns=COLS).to_csv(args.output, index=False)
    log_provenance("01_pubchem_lookup.py", "PubChem PUG REST", f"{len(rows)} names", len(rows), args.output)


if __name__ == "__main__":
    main()
