"""Does the FAERS adverse-event layer separate documented interacting pairs? And is that just co-reporting?
Pairs restricted to compounds that have an AE profile. Compares AUROC of: AE similarity (IDF-weighted Jaccard of enriched terms),
co-report fraction (share of reports that mention both drugs), and the existing target/pathway score.
"""
import itertools, json, time
from pathlib import Path
import numpy as np, pandas as pd, requests
from scipy.stats import mannwhitneyu, spearmanr

C = Path("cache/openfda")
comp = pd.read_csv("data/compounds_final.csv"); ae = pd.read_csv("data/profiles_adverse.csv")
ALIAS = {"dextropropoxyphene": "propoxyphene", "pethidine": "meperidine", "ghb": "sodium oxybate"}
ids = sorted(ae.compound_id.unique()); name = dict(zip(comp.compound_id, comp.name.str.lower()))
N = len(ids)
df = ae.groupby("entity_id").compound_id.nunique(); idf = (np.log(N / df) / np.log(N)).clip(lower=0)
sets = {c: {t: idf[t] for t in ae[ae.compound_id == c].entity_id.unique()} for c in ids}
def wj(a, b):
    k = set(a) | set(b); mn = sum(min(a.get(t, 0), b.get(t, 0)) for t in k); mx = sum(max(a.get(t, 0), b.get(t, 0)) for t in k)
    return mn / mx if mx else 0.0
def total(q, key):
    f = C / f"{key}.json"
    if f.exists(): return json.loads(f.read_text(encoding="utf-8"))["meta"]["results"]["total"]
    for t in range(4):
        r = requests.get("https://api.fda.gov/drug/event.json", params={"search": q, "limit": 1}, headers={"User-Agent": "dm_final_project"}, timeout=60)
        if r.status_code == 200: f.write_text(r.text, encoding="utf-8"); time.sleep(0.5); return r.json()["meta"]["results"]["total"]
        if r.status_code == 404: return 0
        time.sleep(5 * (t + 1))
    raise SystemExit("openFDA failed")
gn = lambda c: ALIAS.get(name[c], name[c])
rows = []
for a, b in itertools.combinations(ids, 2):
    na, nb = total(f'patient.drug.openfda.generic_name:"{gn(a)}"', f"{a}_total"), total(f'patient.drug.openfda.generic_name:"{gn(b)}"', f"{b}_total")
    nab = total(f'patient.drug.openfda.generic_name:"{gn(a)}" AND patient.drug.openfda.generic_name:"{gn(b)}"', f"co_{a}_{b}")
    rows.append(dict(compound_a=a, compound_b=b, ae_sim=wj(sets[a], sets[b]), coreport=nab / max(1, min(na, nb)), n_both=nab))
P = pd.DataFrame(rows); P["key"] = P.apply(lambda r: frozenset((r.compound_a, r.compound_b)), axis=1)
S = pd.read_csv("experiment/results/pair_scores_human.csv"); S["key"] = S.apply(lambda r: frozenset((r.compound_a, r.compound_b)), axis=1)
P = P.merge(S[["key", "score", "target_wjaccard", "pathway_wjaccard"]], on="key", how="left")
idmap = dict(zip(comp.name.str.lower(), comp.compound_id)); k = pd.read_csv("data/known_interactions.csv")
k["key"] = [frozenset((idmap.get(x.lower()), idmap.get(y.lower()))) for x, y in zip(k.name_a, k.name_b)]
P = P.merge(k[["key", "category"]].drop_duplicates("key"), on="key", how="left"); P["known"] = P.category.notna()
print(f"compounds {N}, pairs {len(P)}, known pairs among them: PD {int((P.category=='PD').sum())}, PK {int((P.category=='PK').sum())}")
def auc(col, mask):
    pos, neg = P[mask & P.known][col].dropna(), P[~P.known][col].dropna()
    if len(pos) < 3: return np.nan
    return round(mannwhitneyu(pos, neg, alternative="greater").statistic / (len(pos) * len(neg)), 3)
rows = []
for col in ("ae_sim", "coreport", "target_wjaccard", "pathway_wjaccard", "score"):
    rows.append(dict(layer=col, PD=auc(col, P.category == "PD"), PK=auc(col, P.category == "PK")))
print(pd.DataFrame(rows).to_string(index=False))
print("Spearman(ae_sim, coreport) over all pairs:", round(spearmanr(P.ae_sim, P.coreport).statistic, 3))
low = P.coreport <= P.coreport.median()
Q = P[low | P.known]; pos = Q[Q.known & (Q.category == "PD")]; neg = Q[~Q.known]
print("PD pairs, negatives restricted to LOW co-report pairs: ae_sim AUROC =", round(mannwhitneyu(pos.ae_sim, neg.ae_sim, alternative='greater').statistic / (len(pos) * len(neg)), 3), f"(n_pos {len(pos)}, n_neg {len(neg)})")
print("known PD pairs: median co-report fraction", round(P[P.category == 'PD'].coreport.median(), 4), "vs all other pairs", round(P[~P.known].coreport.median(), 4))
P.drop(columns="key").to_csv("experiment/results/adverse_layer_eval.csv", index=False)
