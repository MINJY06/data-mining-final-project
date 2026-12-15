"""Step 6. Freeze the final conclusions into skill/findings/ so the report always starts from the same result.

Selection rules (all must hold; every one of them is reported in the fact sheet and in the report):
  1. robust        - the pair is in the top 100 of BOTH the "all" and the "no-hub" ranking (pair_scores_human.csv).
  2. cross-class   - the two compounds come from different arms (narcotic / psychotropic / psychiatric / pesticide).
                     Same-arm pairs score high trivially because the arms were built around shared pharmacology.
  3. evidence      - score >= --min-score and entities shared across >= --min-sources databases.
  4. direction     - at least one shared target gene where the direction of effect (activates / blocks) is known
                     for BOTH compounds (data/pair_direction_summary.csv, experiment/24_pair_direction.py).
                     Without this the pair cannot be called stronger or weaker, which is what the question asks.
                     Disable with --no-require-direction.

Note on rule 4: direction was annotated only for the top 12 robust cross-class pairs, so the rule can only
select from within those 12. That is stated in the fact sheet; it is a ranking cut-off, not a cherry-pick.

Outputs
  skill/findings/final_pairs.csv     one row per final pair, with direction counts, a verdict and literature notes
  skill/findings/evidence_table.csv  every shared entity of those pairs; target rows carry the per-gene direction
                                     verdict, which Fig. 3 stacks by colour

Re-run only when you deliberately change the conclusion. The report-writing model reads these files and must
NOT choose pairs itself.

Usage: python experiment/05_freeze_findings.py [--top 6]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import re

import pandas as pd

from common import DATA, FINDINGS, RESULTS

# Compounds that act as monoamine-transporter SUBSTRATES / RELEASERS rather than pure blockers.
# For these, a binary activates/blocks label is wrong in a way that reverses the conclusion: an SSRI
# blocking the transporter blocks the releaser instead of adding to it (see fact sheet section 14).
SUBSTRATE_RELEASERS = {"mdma", "amphetamine", "methamphetamine", "methylenedioxyamphetamine", "cathinone"}
TRANSPORTERS = {"SLC6A2", "SLC6A3", "SLC6A4"}


def verdict_of(same: int, opposite: int) -> str:
    if same and opposite:
        return "mixed (some targets add, some cancel)"
    if same:
        return "potentiation (hypothesis)"
    if opposite:
        return "attenuation (hypothesis)"
    return "direction unknown"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default=str(RESULTS))
    ap.add_argument("--data", default=str(DATA))
    ap.add_argument("--out", default=str(FINDINGS))
    ap.add_argument("--top", type=int, default=6)
    ap.add_argument("--min-score", type=float, default=0.1)
    ap.add_argument("--min-sources", type=int, default=2)
    ap.add_argument("--no-require-direction", dest="require_direction", action="store_false")
    args = ap.parse_args()

    res, dat, out = Path(args.results), Path(args.data), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cf = pd.read_csv(dat / "compounds_final.csv")
    name = dict(zip(cf.compound_id, cf.name))
    arm = dict(zip(cf.compound_id, cf.arm))

    pairs = pd.read_csv(res / "pair_scores_human.csv")
    pairs["name_a"] = pairs.compound_a.map(name)
    pairs["name_b"] = pairs.compound_b.map(name)
    pairs["arm_a"] = pairs.compound_a.map(arm)
    pairs["arm_b"] = pairs.compound_b.map(arm)
    pairs["pair_label"] = pairs.name_a + " + " + pairs.name_b

    n0 = len(pairs)
    pick = pairs[pairs["robust"].astype(str).str.lower().isin(("true", "1"))]
    n_robust = len(pick)
    pick = pick[pick.arm_a != pick.arm_b]
    n_cross = len(pick)
    pick = pick[(pick["score"] >= args.min_score) & (pick["n_sources_shared"] >= args.min_sources)]
    n_evid = len(pick)

    # ---- direction of effect (experiment/24_pair_direction.py)
    ds = pd.read_csv(dat / "pair_direction_summary.csv").rename(
        columns={"pair": "pair_label", "same_direction": "dir_same", "opposite": "dir_opposite",
                 "unknown": "dir_unknown", "n_shared_genes": "dir_genes_checked",
                 "interpretation": "dir_interpretation"})
    keep = ["pair_label", "dir_genes_checked", "dir_same", "dir_opposite", "dir_unknown", "dir_interpretation"]
    pick = pick.merge(ds[keep], on="pair_label", how="left")
    for c in ("dir_genes_checked", "dir_same", "dir_opposite", "dir_unknown"):
        pick[c] = pick[c].fillna(0).astype(int)
    pick["dir_interpretation"] = pick["dir_interpretation"].fillna("not annotated")

    if args.require_direction:
        pick = pick[(pick.dir_same + pick.dir_opposite) > 0]
    n_dir = len(pick)

    pick = pick.sort_values("score", ascending=False).head(args.top).copy()
    pick.insert(0, "rank", range(1, len(pick) + 1))
    pick["direction_verdict"] = [verdict_of(s, o) for s, o in zip(pick.dir_same, pick.dir_opposite)]
    pick["status"] = "computational hypothesis (not clinically validated)"

    # ---- the substrate/releaser defect, applied as a rule rather than by hand
    shared = pd.read_csv(res / "shared_entities_human.csv")
    tgt = shared[shared.level == "target"]
    sh_genes = {key: set(g.entity) for key, g in tgt.groupby(["compound_a", "compound_b"])}
    caveat = []
    for r in pick.itertuples():
        genes = sh_genes.get((r.compound_a, r.compound_b), set())
        rel = {r.name_a.lower(), r.name_b.lower()} & SUBSTRATE_RELEASERS
        if rel and (genes & TRANSPORTERS):
            caveat.append("SUBSTRATE/RELEASER PAIR: " + "/".join(sorted(rel)) + " is carried by the transporter "
                          "and reverses it rather than blocking it, so a blocker of that transporter STOPS it "
                          "instead of adding to it. The direction layer now has a third category and gets this "
                          "right; under the earlier binary activates/blocks label the verdict for this pair was "
                          "the opposite of the human data. Where a gene here is resolved only by PubChem assay "
                          "mode, the same mislabelling can still occur (fact sheet section 14)")
        else:
            caveat.append("")
    pick["direction_caveat"] = caveat

    # ---- triviality check against pharmacological class (experiment/28, 29)
    # Rule 2 above keeps only pairs whose ARMS differ, but an arm records which source list a compound
    # came from (INCB narcotics, WHO psychotropics, psychiatric drugs, pesticides). That is an
    # administrative label, not pharmacology, so two compounds in different arms can still share a
    # mechanism - cocaine (narcotic arm) and mazindol (psychotropic arm) are both dopamine uptake
    # inhibitors, which makes that pair as trivial as the opioid+opioid pairs we exclude. The MeSH
    # class of each compound is attached here so the report cannot present such a pair as a
    # cross-mechanism finding without saying so.
    cpath = res / "pair_class_layer.csv"
    pick["shared_pharm_classes"], pick["class_caveat"] = "", ""
    if cpath.exists():
        pcl = pd.read_csv(cpath)
        pcl["key"] = [frozenset((a, b)) for a, b in zip(pcl.compound_a, pcl.compound_b)]
        shc = dict(zip(pcl.key, pcl.shared_classes.fillna("")))
        pick["shared_pharm_classes"] = [shc.get(frozenset((a, b)), "")
                                        for a, b in zip(pick.compound_a, pick.compound_b)]
        # A shared class is only a triviality warning when the direction layer AGREES that the two
        # compounds push the same way. Where the verdict is attenuation or mixed, the shared label is
        # contradicted by our own direction data (MeSH lists LSD as both a serotonin agonist and a
        # serotonin antagonist, for instance), so say that instead of calling the pair trivial.
        cav = []
        for s, v in zip(pick.shared_pharm_classes, pick.direction_verdict):
            if not s:
                cav.append("")
            elif v.startswith("potentiation"):
                cav.append("SAME MECHANISM CLASS: both compounds are classified as " + s +
                           ", and the direction layer agrees they act the same way, so this pair is "
                           "far less cross-mechanism than the differing source arms suggest - treat it "
                           "as near-trivial (fact sheet section 16)")
            else:
                cav.append("SHARED CLASS LABEL: both compounds are classified as " + s +
                           ", but the direction layer finds '" + v + "', so the shared label does not "
                           "mean a shared mechanism here; MeSH class labels are coarse and a compound "
                           "can carry both agonist and antagonist labels (fact sheet section 16)")
        pick["class_caveat"] = cav

    # ---- mechanism_note arrives with internal compound IDs (F010 inhibits CYP2D6, which metabolises
    # F036). The report cannot quote that, and the reproducibility test on skill/ flagged it, so the
    # IDs are rewritten to compound names here, at the source.
    if "mechanism_note" in pick.columns:
        _id2name = dict(zip(cf.compound_id, cf.name))
        def _names(txt):
            if not isinstance(txt, str) or not txt.strip():
                return txt
            return re.sub(r"\bF\d{3}\b", lambda m: _id2name.get(m.group(0), m.group(0)), txt)
        pick["mechanism_note"] = pick.mechanism_note.map(_names)

    # ---- robustness check: does rule 1 actually mean anything for this pair?
    # A reproducibility test on skill/ found that cocaine + mazindol is labelled robust although the
    # no-hub run finds NO shared targets at all (target_p_nohub = 1.0): every shared gene is a hub, and
    # the pair keeps its rank only through a pathway weighted-Jaccard of 1.0 - which is itself vacuous,
    # because mazindol has just 9 pathways and all 9 are shared. "Robust" is rank-based, so a pair can
    # pass rule 1 on a term that carries no information. Flag it rather than change the rule.
    rob = []
    for r in pick.itertuples():
        bits = []
        if "shared_targets_nohub" in pick.columns and float(getattr(r, "shared_targets_nohub", 1) or 0) == 0:
            bits.append("every shared target gene is a hub gene: the no-hub run finds zero shared targets "
                        "for this pair, so its place in the robust set rests on the pathway term alone")
        npa, npb = float(getattr(r, "n_pathway_a", 0) or 0), float(getattr(r, "n_pathway_b", 0) or 0)
        if float(getattr(r, "pathway_wjaccard", 0) or 0) >= 0.999 and min(npa, npb) <= 10:
            bits.append(f"the pathway overlap is degenerate: the narrower compound has only {int(min(npa, npb))} "
                        "pathways and all of them are shared, so a Jaccard of 1.0 carries no information")
        rob.append("ROBUSTNESS CAVEAT: " + "; ".join(bits) if bits else "")
    pick["robustness_caveat"] = rob

    # ---- curated literature notes (data/pair_literature_notes.csv, hand-checked, PubMed IDs)
    lit_path = dat / "pair_literature_notes.csv"
    if lit_path.exists():
        lit = pd.read_csv(lit_path).rename(columns={"relation": "literature_relation",
                                                    "level_of_evidence": "literature_level"})
        pick = pick.merge(lit, on="pair_label", how="left")
    for c in ("literature_relation", "literature_level", "literature_note", "literature_refs"):
        if c not in pick.columns:
            pick[c] = ""
        pick[c] = pick[c].fillna("none found" if c == "literature_relation" else "")

    # ---- disease context (unchanged)
    dpath = res / "pair_disease_overlap.csv"
    if dpath.exists() and len(pick):
        dis = pd.read_csv(dpath)
        best = dis.sort_values("overlap_p").groupby(["compound_a", "compound_b"]).head(1)
        best = best.rename(columns={"context": "best_disease_context", "overlap_p": "disease_overlap_p",
                                    "genes": "disease_overlap_genes"})
        k = ["compound_a", "compound_b", "best_disease_context", "n_in_disease_set",
             "disease_overlap_p", "disease_overlap_genes"]
        pick = pick.merge(best[k], on=["compound_a", "compound_b"], how="left")

    cols = ["rank", "compound_a", "compound_b", "name_a", "name_b", "arm_a", "arm_b", "pair_label",
            "score", "score_noenzyme", "shared_targets", "shared_pathways", "n_sources_shared",
            "dir_genes_checked", "dir_same", "dir_opposite", "dir_unknown",
            "direction_verdict", "direction_caveat", "dir_interpretation",
            "shared_pharm_classes", "class_caveat",
            "robustness_caveat",
            "literature_relation", "literature_level", "literature_note", "literature_refs",
            "mechanism_note", "status"]
    cols += [c for c in pick.columns if c not in cols]
    pick[cols].to_csv(out / "final_pairs.csv", index=False)

    # ---- evidence table, with the per-gene direction verdict attached to target rows
    ev = shared.merge(pick[["compound_a", "compound_b", "rank", "pair_label"]],
                      on=["compound_a", "compound_b"])
    dg = pd.read_csv(dat / "pair_direction_gene.csv").rename(
        columns={"pair": "pair_label", "gene": "entity", "verdict": "direction"})
    dg["direction"] = dg["direction"].replace({"same direction": "same", "OPPOSITE": "opposite"})
    ev = ev.merge(dg[["pair_label", "entity", "direction", "direction_a", "direction_b"]],
                  on=["pair_label", "entity"], how="left")
    ev.loc[ev.level != "target", "direction"] = ""
    ev.loc[(ev.level == "target") & ev.direction.isna(), "direction"] = "unknown"
    ev.sort_values(["rank", "level", "entity"]).to_csv(out / "evidence_table.csv", index=False)

    # ---- selection funnel, printed so it can be quoted in the report
    print(f"pairs {n0} -> robust {n_robust} -> cross-class {n_cross} -> evidence {n_evid} "
          f"-> direction known {n_dir} -> top {len(pick)}")
    print(pick[["rank", "pair_label", "score", "dir_same", "dir_opposite", "dir_unknown",
                "direction_verdict", "literature_relation"]].to_string(index=False))
    print(f"-> {out}")


if __name__ == "__main__":
    main()
