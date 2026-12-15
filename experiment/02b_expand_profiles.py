"""Step 3 (optional). Expand each compound's target set with STRING neighbours.

Direct overlaps between compounds (and between compounds and disease genes) are rare, so we widen each
target by its high-confidence STRING neighbours. Neighbours are added with evidence_tier=3 (weight 0.3),
relation=string_neighbor_of_target, so they count less than directly observed targets.

Usage: python experiment/02b_expand_profiles.py [--min-score 0.7]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from common import DATA, log_provenance


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(DATA))
    ap.add_argument("--profiles", default="profiles.csv")
    ap.add_argument("--neighbors", default="string_neighbors.csv")
    ap.add_argument("--output", default="profiles_expanded.csv")
    ap.add_argument("--min-score", type=float, default=0.7)
    args = ap.parse_args()

    d = Path(args.data_dir)
    prof = pd.read_csv(d / args.profiles)
    nb = pd.read_csv(d / args.neighbors)
    nb = nb[nb["score"] >= args.min_score]

    targets = prof[prof["entity_type"].isin(["gene", "protein"])]
    merged = targets.merge(nb, left_on="entity_symbol", right_on="seed_gene", how="inner")
    new = pd.DataFrame({
        "compound_id": merged["compound_id"],
        "entity_type": "gene",
        "entity_id": "STRING:" + merged["neighbor"].astype(str),
        "entity_symbol": merged["neighbor"],
        "relation": "string_neighbor_of_target",
        "source_db": "STRING",
        "evidence_type": "predicted",
        "evidence_tier": 3,
        "species": merged["species"].astype(str),
        "value": merged["score"],
        "retrieval_date": merged["retrieval_date"],
    })
    out = pd.concat([prof, new], ignore_index=True).drop_duplicates(
        subset=["compound_id", "entity_type", "entity_symbol", "relation", "source_db"])
    out.to_csv(d / args.output, index=False)
    log_provenance("02b_expand_profiles.py", "STRING neighbours", f"min_score={args.min_score}",
                   len(new), str(d / args.output), data_dir=d)
    print(f"added {len(new)} neighbour rows -> {d / args.output}")


if __name__ == "__main__":
    main()
