"""Sanity check: do documented interacting pairs score higher than the other pairs?
data/known_interactions.csv is compiled from drug-labelling knowledge and MUST be cited/verified before use in the report.
Negatives are 'all other pairs' (not proven non-interacting), so AUROC is a conservative lower bound.
PK (pharmacokinetic, CYP-mediated) pairs are not expected to be captured by target overlap - they test the mechanism layer later.
"""
import argparse
import pandas as pd
from scipy.stats import mannwhitneyu
ap = argparse.ArgumentParser()
ap.add_argument("--scores", default="experiment/results/pair_scores_human.csv")
ap.add_argument("--compounds", default="data/compounds_final.csv")
ap.add_argument("--known", default="data/known_interactions.csv")
ap.add_argument("--out", default="experiment/results/validation_known_pairs_%s.csv")
a = ap.parse_args()
tag = a.scores.rsplit("_", 1)[-1].replace(".csv", "")
c = pd.read_csv(a.compounds); idmap = dict(zip(c.name.str.lower(), c.compound_id))
idmap.update({"mda": idmap.get("mda (tenamfetamine)"), "lsd": idmap.get("lsd (lysergide)")})
s = pd.read_csv(a.scores)
s["key"] = s.apply(lambda r: frozenset((r.compound_a, r.compound_b)), axis=1)
k = pd.read_csv(a.known)
k["ida"], k["idb"] = k.name_a.str.lower().map(idmap), k.name_b.str.lower().map(idmap)
k["key"] = k.apply(lambda r: frozenset((r.ida, r.idb)), axis=1)
s["known"] = s.key.isin(set(k.key))
for col in ("score", "score_nohub"):
    s[col + "_pct"] = s[col].rank(pct=True)
m = k.merge(s[["key", "score", "score_nohub", "score_pct", "score_nohub_pct", "shared_targets", "target_q"]], on="key", how="left")
m["scored"] = m.score.notna()
print(f"[{tag}] known pairs listed {len(k)}, scoreable (both compounds have profile) {int(m.scored.sum())}")
rows = []
for cat in ("PD", "PK", "ALL"):
    mm = m[m.scored & ((m.category == cat) | (cat == "ALL"))]
    pos = s[s.key.isin(set(mm.key))]; neg = s[~s.key.isin(set(m[m.scored].key))]
    for col in ("score", "score_nohub"):
        if len(pos) < 3: continue
        u = mannwhitneyu(pos[col], neg[col], alternative="greater")
        auc = u.statistic / (len(pos) * len(neg))
        rows.append(dict(category=cat, score=col, n_pos=len(pos), AUROC=round(auc, 3), p=u.pvalue, median_percentile=round(pos[col].rank(pct=True).median(), 3) if False else round(m[m.key.isin(set(pos.key))][col + "_pct"].median(), 3),
                         top10pct=round((m[m.key.isin(set(pos.key))][col + "_pct"] >= 0.9).mean(), 2)))
r = pd.DataFrame(rows); print(r.to_string(index=False))
m.drop(columns="key").to_csv(a.out % tag, index=False, encoding="utf-8-sig")
