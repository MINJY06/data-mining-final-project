"""Step 26. Apply the hand-reviewed source decisions to the answer key.

25_verify_known_sources.py collects candidate papers; a person reads them and writes the verdict
into data/known_interaction_source_decisions.csv (one row per pair that changes or gains a source).
This script merges those verdicts into data/known_interactions.csv and prints exactly what changed,
so every edit to the answer key is traceable to a PMID someone looked at.

New columns added to known_interactions.csv:
  source_type        primary pair-specific / class document / secondary review
  source_species     human, or the species if the primary source is not human
  primary_pmid       PubMed ID(s), ';'-separated
  primary_citation   full bibliographic record, fetched from PubMed (not typed from memory)
  decision_note      why the status is what it is
  reviewed_on        date of the review

The script is idempotent: re-running it with the same decisions file changes nothing.

Usage: python experiment/26_apply_verified_sources.py [--dry-run]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from common import DATA, log_provenance

NEW_COLS = ["source_type", "source_species", "primary_pmid", "primary_citation",
            "decision_note", "reviewed_on"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--known", default=str(DATA / "known_interactions.csv"))
    ap.add_argument("--decisions", default=str(DATA / "known_interaction_source_decisions.csv"))
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    k = pd.read_csv(args.known, encoding="utf-8-sig")
    d = pd.read_csv(args.decisions, encoding="utf-8-sig")

    key = ["name_a", "name_b"]
    missing = set(map(tuple, d[key].values)) - set(map(tuple, k[key].values))
    if missing:
        raise SystemExit(f"decision rows that are not in the answer key: {sorted(missing)}")

    for c in NEW_COLS:
        if c not in k.columns:
            k[c] = ""
    k[NEW_COLS] = k[NEW_COLS].fillna("")

    d = d.fillna("")           # an empty cell means "no value", never the string "nan"
    k = k.set_index(key)
    changes = []
    for r in d.set_index(key).itertuples():
        i = r.Index
        old = k.at[i, "verification_status"]
        new = r.new_status
        if old != new:
            changes.append(f"  {i[0]} + {i[1]}: {old} -> {new}")
        k.at[i, "verification_status"] = new
        k.at[i, "source_type"] = r.source_type
        k.at[i, "source_species"] = r.source_species
        k.at[i, "primary_pmid"] = str(r.primary_pmid)
        k.at[i, "primary_citation"] = r.primary_citation
        k.at[i, "decision_note"] = r.decision_note
        k.at[i, "reviewed_on"] = r.reviewed_on
    k = k.reset_index()
    # the column is no longer a to-do list once a pair has been reviewed
    k["source_to_verify"] = [s.replace(" - verify", "") if isinstance(s, str) else s
                             for s in k["source_to_verify"]]

    print(f"{len(d)} reviewed pairs, {len(changes)} status changes:")
    print("\n".join(changes) if changes else "  (none)")
    print("\nstatus counts after the review:")
    print(k.verification_status.value_counts().to_string())
    n_pmid = int((k.primary_pmid.fillna("").astype(str).str.strip() != "").sum())
    print(f"\npairs now carrying a PubMed ID: {n_pmid} of {len(k)}")

    if args.dry_run:
        print("\n[dry run] nothing written")
        return
    k.to_csv(args.known, index=False, encoding="utf-8")
    log_provenance("26_apply_verified_sources.py", "PubMed E-utilities + hand review",
                   "known_interaction_source_decisions.csv", len(d), args.known,
                   f"{len(changes)} status changes; {n_pmid} pairs with a PMID")
    print(f"-> {args.known}")


if __name__ == "__main__":
    main()
