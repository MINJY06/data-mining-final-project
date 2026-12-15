"""Step 4. Score every compound pair for interaction potential.

Three evidence layers (definitions: skill/references/methods_definitions.md):
  target    weighted Jaccard of gene/protein sets (+ hypergeometric p)
  pathway   weighted Jaccard of pathway / AOP key-event sets (+ hypergeometric p)
  mechanism 1.0 if one compound inhibits/induces an enzyme that metabolises the other,
            0.5 if both are substrates of the same enzyme, else 0
score_base = renormalised 0.4*target + 0.3*pathway   (weights are a modelling choice; edit SCORE_WEIGHTS)
score      = score_base, but when a documented enzyme mechanism exists (mechanism > 0): 0.7*score_base + 0.3*mechanism.
             Reason: enzyme data (ClinPGx substrates, CYP-panel inhibitors) are incomplete, so a missing mechanism means "no data", not "no interaction";
             a missing mechanism therefore never lowers a pair's score. score_noenzyme (= score_base) is kept for an independent validation.

Specificity (IDF) weighting: an entity found in df of N compounds gets weight ln(N/df)/ln(N) (1 = unique to one compound,
0 = in every compound), multiplied with the evidence-tier weight. This is a design choice that discounts hub genes
(IDF: Sparck Jones 1972; no peer-reviewed test for target sets was found, so a hub-excluded run is always reported alongside).
Significance: hypergeometric overlap p (Rivals 2007 - equivalent to Fisher's exact test) with Benjamini-Hochberg FDR over all pairs.
Each run is computed twice: all entities ("all") and without hubs (entities present in >= --hub-frac of the compounds, "nohub");
a pair is called robust only if it stays in the top --robust-top of both.
Species: --species human (default, primary) or hmr (human+mouse+rat, rodent genes collapsed to human symbols; supporting).

Outputs (experiment/results/): pair_scores.csv, shared_entities.csv
Usage: python experiment/03_score_pairs.py [--data-dir data --profiles profiles.csv --out-dir experiment/results]
"""
from __future__ import annotations

import argparse
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import false_discovery_control, hypergeom

from common import DATA, EVIDENCE_WEIGHT, LEVELS, RESULTS, norm_symbol

SCORE_WEIGHTS = {"target": 0.4, "pathway": 0.3, "mechanism": 0.3}


def load_profiles(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    sym = df["entity_symbol"].where(df["entity_symbol"].notna(), df["entity_id"])
    df["entity_key"] = sym.map(norm_symbol)
    tier = pd.to_numeric(df["evidence_tier"], errors="coerce")
    df["tier"] = tier.fillna(3).astype(int)
    df["w"] = df["tier"].map(EVIDENCE_WEIGHT).fillna(EVIDENCE_WEIGHT[3])
    return df


def load_profiles_many(paths: list[Path]) -> pd.DataFrame:
    frames = [pd.read_csv(p) for p in paths]
    tmp = Path(paths[0]).parent / "_tmp_concat_profiles.csv"
    pd.concat(frames, ignore_index=True).to_csv(tmp, index=False)
    try:
        return load_profiles(tmp)
    finally:
        tmp.unlink(missing_ok=True)


def active_weights(df: pd.DataFrame) -> dict:
    """Score weights renormalised over the evidence layers that actually have data (documented in the output)."""
    # mechanism is handled per pair in score_run (it only ever adds evidence); only target/pathway are renormalised here
    have = {"target": df["entity_type"].isin(LEVELS["target"]).any(),
            "pathway": df["entity_type"].isin(LEVELS["pathway"]).any(),
            "mechanism": False}
    tot = sum(SCORE_WEIGHTS[k] for k, v in have.items() if v)
    return {k: (SCORE_WEIGHTS[k] / tot if have[k] else 0.0) for k in SCORE_WEIGHTS}


def weighted_jaccard(wa: pd.Series, wb: pd.Series) -> float:
    keys = wa.index.union(wb.index)
    both = pd.concat([wa.reindex(keys, fill_value=0.0), wb.reindex(keys, fill_value=0.0)], axis=1)
    den = both.max(axis=1).sum()
    return float(both.min(axis=1).sum() / den) if den > 0 else 0.0


def hyper_p(N: int, K: int, n: int, k: int) -> float:
    """P(overlap >= k) when drawing n of N items, K of which are 'marked'."""
    if k <= 0 or N <= 0:
        return 1.0
    return float(hypergeom.sf(k - 1, N, K, n))


def mechanism(df: pd.DataFrame, a: str, b: str) -> tuple[float, str]:
    enz = df[df["entity_type"] == "enzyme"]

    def rels(c: str) -> dict[str, set[str]]:
        sub = enz[enz["compound_id"] == c]
        return {k: set(g["relation"].astype(str).str.lower()) for k, g in sub.groupby("entity_key")}

    ra, rb = rels(a), rels(b)
    best, notes = 0.0, []
    for e in sorted(set(ra) & set(rb)):
        for x, y, rx, ry in ((a, b, ra[e], rb[e]), (b, a, rb[e], ra[e])):
            if "substrate_of" in rx and (ry & {"inhibits", "induces"}):
                eff = "inhibits" if "inhibits" in ry else "induces"
                direction = "higher" if eff == "inhibits" else "lower"
                notes.append(f"{y} {eff} {e}, which metabolises {x} (hypothesis: {direction} exposure to {x})")
                best = max(best, 1.0)
        if "substrate_of" in ra[e] and "substrate_of" in rb[e]:
            notes.append(f"{a} and {b} are both substrates of {e} (possible competition)")
            best = max(best, 0.5)
    return best, "; ".join(dict.fromkeys(notes))


def score_run(df: pd.DataFrame, compounds: list[str], use_idf: bool, hub_frac: float | None):
    SW = active_weights(df)
    """Score all pairs on df; hub_frac None = keep every entity, else drop entities present in >= hub_frac of compounds."""
    N = len(compounds)
    weights, universe, info, hubs_removed = {}, {}, {}, {}
    for level in ("target", "pathway"):
        fr = df[df["entity_type"].isin(LEVELS[level])]
        dfreq = fr.groupby("entity_key")["compound_id"].nunique()
        hubs = set(dfreq[dfreq >= hub_frac * N].index) if hub_frac else set()
        hubs_removed[level] = sorted(hubs)
        fr = fr[~fr["entity_key"].isin(hubs)]
        universe[level] = fr["entity_key"].nunique()
        idf = (np.log(N / dfreq) / np.log(N)).clip(lower=0) if use_idf else dfreq * 0 + 1.0
        best = fr.groupby(["compound_id", "entity_key"])["w"].max()
        best = best * best.index.get_level_values("entity_key").map(idf).astype(float)
        weights[level] = {c: (best.xs(c, level=0) if c in best.index.get_level_values(0)
                              else pd.Series(dtype=float)) for c in compounds}
        for (c, k), g in fr.groupby(["compound_id", "entity_key"]):
            info[(c, level, k)] = (";".join(sorted(g["source_db"].astype(str).unique())), int(g["tier"].min()), float(idf.get(k, 1.0)))
    pair_rows, shared_rows = [], []
    for a, b in itertools.combinations(compounds, 2):
        row = {"compound_a": a, "compound_b": b}
        src = set()
        for level in ("target", "pathway"):
            wa, wb = weights[level][a], weights[level][b]
            shared = sorted(set(wa.index) & set(wb.index))
            row[f"n_{level}_a"], row[f"n_{level}_b"] = len(wa), len(wb)
            row[f"shared_{level}s"] = len(shared)
            row[f"{level}_wjaccard"] = round(weighted_jaccard(wa, wb), 4)
            row[f"{level}_p"] = hyper_p(universe[level], len(wa), len(wb), len(shared))
            for k in shared:
                sa, ta, ia = info[(a, level, k)]
                sb, tb, _ = info[(b, level, k)]
                src.update(sa.split(";") + sb.split(";"))
                shared_rows.append({"compound_a": a, "compound_b": b, "level": level, "entity": k, "idf": round(ia, 3),
                                    "sources_a": sa, "sources_b": sb, "tier_a": ta, "tier_b": tb})
        mech, note = mechanism(df, a, b)
        row["mechanism_score"], row["mechanism_note"] = mech, note
        if mech > 0:
            src.update(df[(df["entity_type"] == "enzyme") & df["compound_id"].isin([a, b])]["source_db"].astype(str))
        row["n_sources_shared"] = len(src)
        base = SW["target"] * row["target_wjaccard"] + SW["pathway"] * row["pathway_wjaccard"]
        row["score_noenzyme"] = round(base, 4)
        row["score"] = round((1 - SCORE_WEIGHTS["mechanism"]) * base + SCORE_WEIGHTS["mechanism"] * mech, 4) if mech > 0 else round(base, 4)
        pair_rows.append(row)
    pairs = pd.DataFrame(pair_rows)
    for level in ("target", "pathway"):
        p = pairs[f"{level}_p"].to_numpy()
        pairs[f"{level}_q"] = false_discovery_control(p, method="bh") if len(p) else p
    return pairs, pd.DataFrame(shared_rows), hubs_removed


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(DATA))
    ap.add_argument("--profiles", nargs="+", default=["profiles.csv", "profiles_pathways.csv", "profiles_enzymes.csv", "profiles_ctd.csv"])
    ap.add_argument("--out-dir", default=str(RESULTS))
    ap.add_argument("--species", choices=["human", "hmr"], default="human")
    ap.add_argument("--no-idf", action="store_true")
    ap.add_argument("--hub-frac", type=float, default=0.25)
    ap.add_argument("--robust-top", type=int, default=100)
    args = ap.parse_args()

    files = [Path(args.data_dir) / f for f in args.profiles if (Path(args.data_dir) / f).exists()]
    df = load_profiles_many(files)
    if df.empty:
        raise SystemExit("profiles file is empty - collect data first (see data/README.md)")
    if args.species == "human":
        df = df[df["species"].fillna("Homo sapiens") == "Homo sapiens"]
    compounds = sorted(df["compound_id"].unique())

    allp, shared_all, _ = score_run(df, compounds, not args.no_idf, None)
    nohp, shared_nohub, hubs = score_run(df, compounds, not args.no_idf, args.hub_frac)
    keep = ["compound_a", "compound_b"]
    pairs = allp.merge(nohp[keep + ["score", "shared_targets", "target_p", "target_q"]], on=keep, suffixes=("", "_nohub"))
    pairs["rank_all"] = pairs["score"].rank(ascending=False, method="min").astype(int)
    pairs["rank_nohub"] = pairs["score_nohub"].rank(ascending=False, method="min").astype(int)
    pairs["robust"] = (pairs["rank_all"] <= args.robust_top) & (pairs["rank_nohub"] <= args.robust_top) & (pairs["score"] > 0)
    pairs = pairs.sort_values("score", ascending=False)

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    tag = args.species
    pairs.to_csv(out / f"pair_scores_{tag}.csv", index=False)
    shared_all.to_csv(out / f"shared_entities_{tag}.csv", index=False)
    pairs.to_csv(out / "pair_scores.csv", index=False)      # kept for downstream scripts (04, 05, figures)
    shared_all.to_csv(out / "shared_entities.csv", index=False)
    Path(out / f"hubs_removed_{tag}.txt").write_text("\n".join(hubs["target"]), encoding="utf-8")
    print("score weights (renormalised over layers with data):", {k: round(v, 3) for k, v in active_weights(df).items()})
    print(f"species={tag} compounds={len(compounds)} pairs={len(pairs)} | hubs removed in 'nohub' run: {hubs['target']}")
    print(pairs[["compound_a", "compound_b", "shared_targets", "shared_targets_nohub", "target_q", "score", "score_nohub", "robust"]].head(12).to_string(index=False))
    print(f"significant pairs (target FDR<0.05): all={int((pairs.target_q < 0.05).sum())}, nohub={int((pairs.target_q_nohub < 0.05).sum())}; robust={int(pairs.robust.sum())}")
    print(f"-> {out}")


if __name__ == "__main__":
    main()
