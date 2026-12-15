"""Step 29. Build and EVALUATE the pharmacological-class layer, separately from the pair score.

Two variants, both computed for all pairs:

  (a) class_overlap  - IDF-weighted Jaccard of the two compounds' MeSH pharmacological classes,
                       the same shape as the target and pathway levels of the main score.
  (b) cns_depressant - a PRE-SPECIFIED rule: both compounds carry at least one class from a fixed
                       list of central-nervous-system depressant classes. This is the rule aimed at
                       the blind spot (opioid + benzodiazepine), because those two drugs do NOT
                       share a class: opioids are Narcotics / Analgesics, Opioid and benzodiazepines
                       are GABA Modulators / Hypnotics and Sedatives. Only a super-category links them.

The depressant list below was fixed BEFORE any AUROC was computed, on pharmacological grounds:
classes whose definition is depression of CNS activity. Anticonvulsants and Antipsychotic Agents are
deliberately EXCLUDED - not every anticonvulsant or antipsychotic is a CNS depressant, and including
them would have been a choice made to improve the result.

Neither variant is added to the pair score. Both are label-based, and the sedation pairs in the
answer key exist because a regulator issued a CLASS warning, so scoring them with class labels is
partly circular - the same problem as the enzyme layer. The point of this script is to measure how
much of the blind spot is recoverable at all, and at what price in false positives.

Usage: python experiment/29_class_layer_eval.py
"""
from __future__ import annotations

import itertools
import math

import pandas as pd
from scipy.stats import mannwhitneyu

from common import DATA, RESULTS, log_provenance

# PRE-SPECIFIED before looking at any result (see docstring).
CNS_DEPRESSANT_CLASSES = {
    "Narcotics",
    "Analgesics, Opioid",
    "Hypnotics and Sedatives",
    "GABA Modulators",
    "Anti-Anxiety Agents",
    "Anesthetics, Intravenous",
    "Adjuvants, Anesthesia",
    "Central Nervous System Depressants",
    "Barbiturates",
}


# POST-HOC sensitivity set, added AFTER seeing the first result and labelled as such wherever it is
# reported. Reason: "Anti-Anxiety Agents" is an INDICATION class, not a depressant mechanism, and it
# pulled SSRIs (fluvoxamine) into the flagged set. The pre-specified rule above is still the primary
# result; this variant only shows how much of the flagging depended on that one class.
CNS_DEPRESSANT_STRICT = CNS_DEPRESSANT_CLASSES - {"Anti-Anxiety Agents"}


def auroc(pos: pd.Series, neg: pd.Series):
    if len(pos) < 3 or len(neg) < 3:
        return None
    u = mannwhitneyu(pos, neg, alternative="greater")
    return u.statistic / (len(pos) * len(neg)), u.pvalue, len(pos)


def main() -> None:
    cls = pd.read_csv(DATA / "compound_mesh_classes.csv")
    comp = pd.read_csv(DATA / "compounds_final.csv")
    name = dict(zip(comp.compound_id, comp.name))
    arm = dict(zip(comp.compound_id, comp.arm))

    sets = cls.groupby("compound_id").mesh_class.apply(set).to_dict()
    scored = pd.read_csv(RESULTS / "pair_scores_human.csv")
    ids = sorted(set(scored.compound_a) | set(scored.compound_b))

    # IDF over compounds that have any class at all
    n_doc = sum(1 for i in ids if sets.get(i))
    df = {}
    for i in ids:
        for c in sets.get(i, ()):
            df[c] = df.get(c, 0) + 1
    idf = {c: math.log(n_doc / k) + 1.0 for c, k in df.items()}

    rows = []
    for a, b in itertools.combinations(ids, 2):
        A, B = sets.get(a, set()), sets.get(b, set())
        inter, union = A & B, A | B
        wj = (sum(idf[c] for c in inter) / sum(idf[c] for c in union)) if union else 0.0
        dep_a, dep_b = A & CNS_DEPRESSANT_CLASSES, B & CNS_DEPRESSANT_CLASSES
        rows.append({
            "compound_a": a, "compound_b": b, "name_a": name.get(a), "name_b": name.get(b),
            "arm_a": arm.get(a), "arm_b": arm.get(b),
            "n_class_a": len(A), "n_class_b": len(B),
            "shared_classes": "; ".join(sorted(inter)), "n_shared_classes": len(inter),
            "class_overlap": round(wj, 4),
            "both_cns_depressant": "yes" if (dep_a and dep_b) else "no",
            "both_cns_depressant_strict": "yes" if ((A & CNS_DEPRESSANT_STRICT) and
                                                    (B & CNS_DEPRESSANT_STRICT)) else "no",
            "cns_classes_a": "; ".join(sorted(dep_a)), "cns_classes_b": "; ".join(sorted(dep_b)),
            "either_missing_classes": "yes" if (not A or not B) else "no",
        })
    P = pd.DataFrame(rows)
    P["cns_depressant"] = (P.both_cns_depressant == "yes").astype(int)
    P["cns_depressant_strict"] = (P.both_cns_depressant_strict == "yes").astype(int)
    out = RESULTS / "pair_class_layer.csv"
    P.to_csv(out, index=False)

    # ---- evaluation against the answer key
    k = pd.read_csv(DATA / "known_interactions.csv")
    nm2id = {v: kk for kk, v in name.items()}
    k["a"] = k.name_a.map(nm2id); k["b"] = k.name_b.map(nm2id)
    k = k.dropna(subset=["a", "b"])
    k["key"] = [frozenset((x, y)) for x, y in zip(k.a, k.b)]
    P["key"] = [frozenset((x, y)) for x, y in zip(P.compound_a, P.compound_b)]
    known = set(k.key)
    sed = set(k[k.mechanism.str.contains("CNS")].key)          # opioid/barbiturate + benzodiazepine
    pdx = set(k[k.category == "PD"].key); pkx = set(k[k.category == "PK"].key)

    print(f"pairs {len(P)}; both compounds have classes: {(P.either_missing_classes == 'no').sum()}")
    print(f"MeSH class coverage: {n_doc}/{len(ids)} scored compounds\n")

    neg = P[~P.key.isin(known)]
    print("AUROC of the class layer against the answer key (never merged into the pair score):")
    for label, subset in [("all known pairs", known), ("PD pairs", pdx), ("PK pairs", pkx),
                          ("sedation pairs (the blind spot)", sed),
                          ("PD except sedation", pdx - sed)]:
        for col in ("class_overlap", "cns_depressant", "cns_depressant_strict"):
            r = auroc(P[P.key.isin(subset)][col], neg[col])
            txt = "n/a" if r is None else f"AUROC {r[0]:.2f} (p {r[1]:.2g}), n={r[2]}"
            print(f"  {label:<34} {col:<16} {txt}")
    print()

    # false-positive side: how selective is the pre-specified rule?
    flag = P[P.cns_depressant == 1]
    print(f"the CNS-depressant rule flags {len(flag)} of {len(P)} pairs ({100*len(flag)/len(P):.1f}%)")
    print(f"  of the {len(sed)} sedation pairs it flags "
          f"{int(P[P.key.isin(sed)].cns_depressant.sum())}")
    print(f"  of all {len(known)} known pairs it flags {int(P[P.key.isin(known)].cns_depressant.sum())}")
    hit = int(P[P.key.isin(known) & (P.cns_depressant == 1)].shape[0])
    print(f"  precision against the answer key: {hit}/{len(flag)} = {hit/max(len(flag),1):.3f} "
          f"(the answer key is not a complete list of true interactions, so this is a floor)")
    fl2 = P[P.cns_depressant_strict == 1]
    hit2 = int(P[P.key.isin(known) & (P.cns_depressant_strict == 1)].shape[0])
    print(f"  POST-HOC variant without 'Anti-Anxiety Agents': flags {len(fl2)} pairs, "
          f"{int(P[P.key.isin(sed)].cns_depressant_strict.sum())}/{len(sed)} sedation pairs, "
          f"precision {hit2}/{len(fl2)} = {hit2/max(len(fl2),1):.3f}")

    # what the main score does on the same pairs, for the comparison table
    S = pd.read_csv(RESULTS / "pair_scores_human.csv")
    S["key"] = [frozenset((x, y)) for x, y in zip(S.compound_a, S.compound_b)]
    r = auroc(S[S.key.isin(sed)].score, S[~S.key.isin(known)].score)
    print(f"\nfor comparison, the main score on the same sedation pairs: "
          f"AUROC {r[0]:.2f} (p {r[1]:.2g}), n={r[2]}")

    log_provenance("29_class_layer_eval.py", "derived", "MeSH class overlap + pre-specified CNS rule",
                   len(P), str(out), "evaluated separately; NOT added to the pair score")
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
