"""Step 2b. Fetch STRING interaction partners for seed genes (STRING REST API).

functional network = all evidence channels; physical network = proteins that physically bind/complex.
The score is on a 0-1000 scale (reported by the API as 0-1). We keep score >= --score (default 0.7).
escore = experiments, dscore = curated databases, tscore = text mining.

Usage: python experiment/02_fetch_string.py --genes-from data/profiles.csv --network-type physical
       python experiment/02_fetch_string.py --genes GENE1 GENE2
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import time

import pandas as pd
import requests

from common import DATA, log_provenance

API = "https://string-db.org/api/tsv/interaction_partners"
CALLER = "dm_final_project"  # generic client name, no personal info


def fetch(gene: str, species: int, score: float, limit: int, network_type: str) -> pd.DataFrame:
    params = {"identifiers": gene, "species": species, "required_score": int(score * 1000),
              "limit": limit, "network_type": network_type, "caller_identity": CALLER}
    r = requests.get(API, params=params, timeout=60)
    r.raise_for_status()
    if not r.text.strip():
        return pd.DataFrame()
    return pd.read_csv(io.StringIO(r.text), sep="\t")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--genes", nargs="*", default=[])
    ap.add_argument("--genes-from", help="profiles.csv; uses entity_type gene/protein symbols")
    ap.add_argument("--species", type=int, default=9606, help="NCBI taxon id (9606 human, 10116 rat)")
    ap.add_argument("--score", type=float, default=0.7)
    ap.add_argument("--limit", type=int, default=15)
    ap.add_argument("--network-type", choices=["functional", "physical"], default="functional")
    ap.add_argument("--output", default=str(DATA / "string_neighbors.csv"))
    ap.add_argument("--sleep", type=float, default=1.0)
    args = ap.parse_args()

    genes = list(args.genes)
    if args.genes_from:
        p = pd.read_csv(args.genes_from)
        genes += p.loc[p["entity_type"].isin(["gene", "protein"]), "entity_symbol"].dropna().unique().tolist()
    genes = sorted(set(genes))

    today = dt.date.today().isoformat()
    out = []
    for g in genes:
        try:
            df = fetch(g, args.species, args.score, args.limit, args.network_type)
        except requests.RequestException as e:
            print(f"[warn] {g}: {e}")
            continue
        for _, r in df.iterrows():
            out.append({"seed_gene": g, "neighbor": r["preferredName_B"], "score": r["score"],
                        "escore": r.get("escore"), "dscore": r.get("dscore"), "tscore": r.get("tscore"),
                        "network_type": args.network_type, "species": args.species,
                        "retrieval_date": today})
        time.sleep(args.sleep)

    pd.DataFrame(out).to_csv(args.output, index=False)
    log_provenance("02_fetch_string.py", "STRING API", f"{len(genes)} seed genes, score>={args.score}, "
                   f"{args.network_type}, taxon {args.species}", len(out), args.output)
    print(f"{len(out)} edges for {len(genes)} seed genes -> {args.output}")


if __name__ == "__main__":
    main()
