"""Report figures and tables (all numbers are read from data/ and experiment/results, none typed in).

Fig. 1 selection funnel | Fig. 2 pair-score heatmap | Fig. 3 evidence breakdown of the FROZEN final pairs (only if
skill/findings/final_pairs.csv exists) | Fig. 4 validation AUROC | Fig. S1 records per database | Table 1 coverage.
Usage: python skill/scripts/make_figures.py   -> report/figures/*.png, report/tables/*.md
"""
import re
from itertools import combinations
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from scipy.stats import mannwhitneyu

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data"; R = ROOT / "experiment" / "results"
OUT = ROOT / "report" / "figures"; TAB = ROOT / "report" / "tables"
OUT.mkdir(parents=True, exist_ok=True); TAB.mkdir(parents=True, exist_ok=True)
ARM_COL = {"narcotic": "#D55E00", "psychotropic": "#0072B2", "psychiatric": "#009E73", "pesticide": "#CC79A7"}   # colour-blind safe
ARM_LAB = {"narcotic": "Narcotic (INCB Yellow)", "psychotropic": "Psychotropic (INCB Green)", "psychiatric": "Psychiatric (WHO ATC N05A/N06A)", "pesticide": "Pesticide (course list)"}
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "font.family": "DejaVu Sans"})
final = pd.read_csv(D / "compounds_final.csv")

# ---------------------------------------------------------------- Fig 1: selection funnel
inc_pool = pd.read_csv(D / "candidate_pool_availability.csv")
inc_all = pd.read_csv(D / "compounds_incb_selected_all_eligible.csv")
inc_sel = pd.read_csv(D / "compounds_incb_selected.csv")
mix = inc_pool.name.str.contains(re.compile("CANNABIS|OPIUM|POPPY|COCA LEAF", re.I)).sum()
ps_pool = pd.read_csv(D / "pool_other_arms_availability.csv")
ps_el = pd.read_csv(D / "compounds_other_arms_selected_psych_eligible.csv")
ps_sel = final[final.arm == "psychiatric"]; pe_sel = final[final.arm == "pesticide"]
funnels = {
    "INCB controlled substances\n(narcotic + psychotropic)": [
        ("INCB rows with a PubChem CID\n(unique CIDs)", len(inc_pool)), ("single compounds\n(mixtures removed)", len(inc_pool) - mix),
        ("enough data: one DB >= 10,\nthe other >= 5", len(inc_all)), ("structure groups", inc_all.group.nunique()),
        ("kept (max 2 per group)", len(inc_sel))],
    "Psychiatric drugs\n(WHO ATC N05A / N06A)": [
        ("ATC single ingredients\nresolved to a CID", int((ps_pool := ps_pool[ps_pool.arm == 'psychiatric']).shape[0])),
        ("enough data: one DB >= 10,\nthe other >= 5", len(ps_el)), ("structure groups", ps_el.group.nunique()), ("kept (1 per group, top 12)", len(ps_sel))],
    "Pesticides\n(course list)": [
        ("course list with a CID", int((pd.read_csv(D / 'pool_other_arms_availability.csv').arm == 'pesticide').sum())),
        ("PubChem genes >= 10", len(pe_sel))],
}
from matplotlib.patches import FancyBboxPatch
POOL_COL = {"INCB controlled substances\n(narcotic + psychotropic)": "#0072B2", "Psychiatric drugs\n(WHO ATC N05A / N06A)": "#009E73", "Pesticides\n(course list)": "#CC79A7"}
STEP_TXT = {  # plain-language label per step, in the same order as `funnels`
    "INCB controlled substances\n(narcotic + psychotropic)": ["controlled\nsubstances", "single\ncompounds", "enough\ntarget data", "structure\nfamilies", "kept\n(max 2 per family)"],
    "Psychiatric drugs\n(WHO ATC N05A / N06A)": ["psychiatric\ndrugs", "enough\ntarget data", "structure\nfamilies", "kept\n(1 per family, top 12)"],
    "Pesticides\n(course list)": ["pesticides on\ncourse list", ">= 10 target genes\n(kept)"]}
fig, ax = plt.subplots(figsize=(13, 6.4)); ax.set_xlim(-0.1, 14.4); ax.set_ylim(-0.7, 4.3); ax.axis("off")
for r, (title, steps) in enumerate(funnels.items()):
    y = 3.45 - r * 1.6; c = POOL_COL[title]
    ax.text(0.0, y + 0.62, title.replace("\n", " "), fontsize=10.5, fontweight="bold", color=c, va="bottom")
    for i, (lab, v) in enumerate(steps):
        x = 0.0 + i * 2.55; last = i == len(steps) - 1
        ax.add_patch(FancyBboxPatch((x, y - 0.5), 2.05, 1.0, boxstyle="round,pad=0.02,rounding_size=0.12", fc=c if last else "white", ec=c, lw=2))
        ax.text(x + 1.02, y + 0.17, str(v), ha="center", va="center", fontsize=17, fontweight="bold", color="white" if last else c)
        ax.text(x + 1.02, y - 0.22, STEP_TXT[title][i], ha="center", va="center", fontsize=8, color="white" if last else "#333")
        if not last: ax.annotate("", xy=(x + 2.5, y), xytext=(x + 2.07, y), arrowprops=dict(arrowstyle="-|>", color="#555", lw=1.5))
    xe = (len(steps) - 1) * 2.55 + 2.05
    ax.annotate("", xy=(12.4, 1.85 + (1 - r) * 0.3), xytext=(xe + 0.05, y), arrowprops=dict(arrowstyle="-|>", color="#999", lw=1.2))
ax.add_patch(FancyBboxPatch((12.45, 1.35), 1.9, 1.0, boxstyle="round,pad=0.02,rounding_size=0.12", fc="#222", ec="#222"))
ax.text(13.4, 2.03, str(len(final)), ha="center", va="center", fontsize=22, fontweight="bold", color="white"); ax.text(13.4, 1.6, "compounds\nanalysed", ha="center", va="center", fontsize=9, color="white")
fig.suptitle(f"Fig. 1  How the {len(final)} compounds were chosen: filter by available data, then keep one or two per structure family", x=0.01, ha="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.015, "Data = ChEMBL human targets and PubChem BioAssay genes (human + mouse + rat, rodent genes mapped to human symbols). 'Enough target data' = one database >= 10 genes and the other >= 5\n"
         "(pesticides: PubChem >= 10 only, because ChEMBL does not cover them). Structure family = Morgan-fingerprint similarity clusters; this keeps one chemical family (e.g. benzodiazepines) from filling the list.", fontsize=7.5, color="#444")
fig.subplots_adjust(top=0.92, bottom=0.12, left=0.02, right=0.99); fig.savefig(OUT / "fig1_selection_funnel.png", dpi=300); plt.close(fig)

# ---------------------------------------------------------------- Fig 2: pair heatmap
S = pd.read_csv(R / "pair_scores_human.csv")
names = dict(zip(final.compound_id, final.name)); arm = dict(zip(final.compound_id, final.arm))
ids = sorted(set(S.compound_a) | set(S.compound_b), key=lambda c: (["narcotic", "psychotropic", "psychiatric", "pesticide"].index(arm[c]), names[c].lower()))
idx = {c: i for i, c in enumerate(ids)}; M = np.full((len(ids), len(ids)), np.nan)
for r in S.itertuples():
    M[idx[r.compound_a], idx[r.compound_b]] = M[idx[r.compound_b], idx[r.compound_a]] = r.score
missing = [names[c] for c in final.compound_id if c not in idx]
fig = plt.figure(figsize=(10.8, 11.2)); ax = fig.add_axes([0.17, 0.17, 0.71, 0.72])
im = ax.imshow(M, cmap="viridis", vmin=0, vmax=np.nanpercentile(M, 99), interpolation="nearest")
ax.set_xticks(range(len(ids))); ax.set_yticks(range(len(ids)))
ax.set_xticklabels([names[c] for c in ids], rotation=90, fontsize=7); ax.set_yticklabels([names[c] for c in ids], fontsize=7)
for lab, c in zip(ax.get_xticklabels(), ids): lab.set_color(ARM_COL[arm[c]])
for lab, c in zip(ax.get_yticklabels(), ids): lab.set_color(ARM_COL[arm[c]])
ax.spines[:].set_visible(False); ax.tick_params(length=0)
cuts = np.cumsum([sum(arm[c] == a for c in ids) for a in ARM_COL])[:-1] - 0.5
for k in cuts: ax.axhline(k, color="white", lw=1.6); ax.axvline(k, color="white", lw=1.6)
cross = S[(S.robust) & S.apply(lambda r: arm[r.compound_a] != arm[r.compound_b], axis=1)].sort_values("score", ascending=False).head(8)
for r in cross.itertuples():
    for (i, j) in ((idx[r.compound_a], idx[r.compound_b]), (idx[r.compound_b], idx[r.compound_a])):
        ax.add_patch(Rectangle((j - .5, i - .5), 1, 1, fill=False, ec="red", lw=1.4))
cax = fig.add_axes([0.905, 0.17, 0.014, 0.72]); cb = fig.colorbar(im, cax=cax); cb.set_label("interaction-potential score", fontsize=9); cb.ax.tick_params(labelsize=8)
fig.text(0.015, 0.965, "Fig. S2  Overview of all pair scores (same-class blocks are expected)", fontsize=12.5, fontweight="bold")
for k, a in enumerate(ARM_COL): fig.text(0.015 + 0.245 * k, 0.935, "■ " + ARM_LAB[a].split(" (")[0], color=ARM_COL[a], fontsize=9.5, fontweight="bold")
fig.text(0.015, 0.905, "Score = shared genes + shared pathways, down-weighted for genes/pathways common to many compounds (hubs).", fontsize=8.5, color="#333")
fig.text(0.015, 0.052, "Red boxes: the 8 strongest cross-class pairs that stay in the top 100 both with and without hub genes.   "
         "Bright blocks inside a class (e.g. DMT, psilocin, 2C-B, mescaline; the pyrethroids) are expected, not informative.", fontsize=8, color="#333", wrap=True)
if missing: fig.text(0.015, 0.018, "Not shown (no human gene profile after the potency filter): " + ", ".join(missing), fontsize=8, color="#444")
fig.savefig(OUT / "figS2_pair_heatmap.png", dpi=300); plt.close(fig)

# ---------------------------------------------------------------- Fig 2: top cross-class pairs, with the genes behind each
SH = pd.read_csv(R / "shared_entities_human.csv"); hubs = set(open(R / "hubs_removed_human.txt", encoding="utf-8").read().split())
tg = SH[SH.level == "target"]
def genes_for(a_, b_):
    g = tg[((tg.compound_a == a_) & (tg.compound_b == b_)) | ((tg.compound_a == b_) & (tg.compound_b == a_))].entity.drop_duplicates().tolist()
    g = sorted(g, key=lambda x: (x in hubs, x)); return g
topx = S[(S.robust) & S.apply(lambda r: arm[r.compound_a] != arm[r.compound_b], axis=1)].sort_values("score", ascending=False).head(12)
fig, ax = plt.subplots(figsize=(12.5, 6.4))
for j, r in enumerate(topx.itertuples()):
    y = len(topx) - 1 - j; g = genes_for(r.compound_a, r.compound_b)
    ax.barh(y, r.score, color="#0072B2", height=0.62)
    ax.text(r.score + 0.012, y, f"{int(r.shared_targets)} genes, {int(r.shared_pathways)} pathways", va="center", fontsize=8.5, fontweight="bold")
    shown = ", ".join(g[:6]) + (f"  (+{len(g) - 6} more)" if len(g) > 6 else "")
    ax.text(1.08, y, shown, va="center", ha="left", fontsize=7.8, color="#444")
ax.set_yticks(range(len(topx))); ax.set_yticklabels([f"{names[r.compound_a]} ({arm[r.compound_a]})  +  {names[r.compound_b]} ({arm[r.compound_b]})" for r in reversed(list(topx.itertuples()))], fontsize=8.5)
ax.set_xlim(0, 1.95); ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8]); ax.set_xlabel("interaction-potential score (shared targets and pathways; lifted when an enzyme mechanism is documented)", loc="left")
ax.text(1.08, len(topx) - 0.3, "examples of the shared genes (uncommon genes listed first)", ha="left", fontsize=8, color="#444", style="italic")
ax.spines["bottom"].set_bounds(0, 0.8)
fig.suptitle("Fig. 2  Strongest candidate pairs from DIFFERENT compound classes, and the genes they share", x=0.01, ha="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.01, "Only pairs that stay in the top 100 both with and without very common (hub) genes are shown. Same-class pairs (e.g. two hallucinogens) always share many genes and are left out here (see Fig. S2).\n"
         "These are candidates, not confirmed interactions.", fontsize=7.5, color="#444")
fig.tight_layout(rect=(0, 0.04, 1, 0.94)); fig.savefig(OUT / "fig2_top_pairs.png", dpi=300); plt.close(fig)

# ---------------------------------------------------------------- Fig 4: where did the documented pairs land in our ranking?
import textwrap
k = pd.read_csv(D / "known_interactions.csv"); idmap = dict(zip(final.name.str.lower(), final.compound_id))
S["key"] = S.apply(lambda r: frozenset((r.compound_a, r.compound_b)), axis=1)
k["key"] = [frozenset((idmap[a.lower()], idmap[b.lower()])) for a, b in zip(k.name_a, k.name_b)]
S["pct"] = S.score.rank(pct=True) * 100
K = k.merge(S[["key", "pct"]], on="key", how="inner")
order = K.groupby("mechanism").pct.median().sort_values().index.tolist()
rng = np.random.default_rng(0)
fig, ax = plt.subplots(figsize=(11.5, 5.8))
for i, m_ in enumerate(order):
    g = K[K.mechanism == m_]; c = "#0072B2" if (g.category == "PK").all() else "#E69F00"
    y = i + rng.uniform(-0.17, 0.17, len(g)); good = g.verification_status.isin(["verified", "class-level"]).values
    ax.scatter(g.pct[good], y[good], s=46, color=c, alpha=0.85, edgecolor="white", lw=0.6, zorder=3)
    ax.scatter(g.pct[~good], y[~good], s=46, facecolor="white", edgecolor=c, lw=1.4, zorder=3)
    ax.plot([g.pct.median()] * 2, [i - 0.3, i + 0.3], color="#222", lw=2.4, zorder=4)
    ax.text(101, i, f"median {g.pct.median():.0f}%  (n={len(g)})", va="center", fontsize=8)
ax.axvline(50, color="#888", ls="--", lw=1); ax.text(50, len(order) - 0.35, "random pairs land here", ha="center", fontsize=8, color="#555")
ax.set_yticks(range(len(order))); ax.set_yticklabels(["\n".join(textwrap.wrap(m_, 44)) for m_ in order], fontsize=8)
ax.set_xlim(0, 100); ax.set_xlabel("position of the pair in our ranking of all 1,035 pairs   (100% = ranked highest, 0% = lowest)")
ax.scatter([], [], color="#0072B2", label="metabolic (CYP / exposure) interaction"); ax.scatter([], [], color="#E69F00", label="pharmacodynamic interaction (sedation, serotonin, QT)")
ax.scatter([], [], facecolor="white", edgecolor="#555", lw=1.4, label="hollow = weak or no source found"); ax.plot([], [], color="#222", lw=2.4, label="median of the group"); ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.33), ncol=2, frameon=False, fontsize=8.5)
fig.suptitle("Fig. 4  Answer-key test: shared-target pairs rank high, additive-sedation pairs do not", x=0.01, ha="left", fontsize=12, fontweight="bold")
fig.text(0.01, 0.005, f"Each dot is one documented interacting pair ({len(K)} pairs; sources searched, see data/known_interactions.csv). Dots on the right = our score found it.\nPairs that share nothing tie at the same low position (the stack at about 10%).", fontsize=7.5, color="#444")
fig.tight_layout(rect=(0, 0.04, 0.93, 0.94)); fig.savefig(OUT / "fig4_validation_ranks.png", dpi=300); plt.close(fig)

# ---------------------------------------------------------------- Table 1 + Fig. S1: records per database
def md_table(df, fmt="{:.2f}"):
    cols = list(df.columns); L = ["| " + " | ".join(map(str, cols)) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for _, r in df.iterrows():
        L.append("| " + " | ".join("" if pd.isna(v) else (fmt.format(v) if isinstance(v, float) else str(v)) for v in r) + " |")
    return "\n".join(L) + "\n"
prof = pd.concat([pd.read_csv(D / f) for f in ("profiles.csv", "profiles_pathways.csv")], ignore_index=True)
prof["database"] = prof.source_db.str.replace(r" \(.*\)", "", regex=True)
cov = prof.groupby(["database", "entity_type"]).size().unstack(fill_value=0)
cov = cov.loc[cov.sum(axis=1).sort_values().index]
fig, ax = plt.subplots(figsize=(7, 0.6 * len(cov) + 1.8)); cov.plot(kind="barh", stacked=True, ax=ax, width=0.7, color=["#0072B2", "#E69F00", "#009E73", "#CC79A7"][: cov.shape[1]])
ax.set_xlabel("Records extracted (profile rows)"); ax.set_ylabel(""); ax.legend(title="Entity type", frameon=False, loc="lower right")
ax.set_title("Fig. S1  Records extracted per database and entity type", loc="left", fontweight="bold", fontsize=11)
fig.tight_layout(); fig.savefig(OUT / "figS1_data_coverage.png", dpi=300); plt.close(fig)
t = cov.copy(); t["total"] = t.sum(axis=1); t = t.reset_index().rename(columns={"database": "Database"})
t["compounds"] = [prof[prof.database == d].compound_id.nunique() for d in t.Database]
(TAB / "table1_coverage.md").write_text(md_table(t, "{:.0f}"), encoding="utf-8"); t.to_csv(TAB / "table1_coverage.csv", index=False)

# ---------------------------------------------------------------- Fig. 3 + Table 2: only after the final pairs are frozen
FIND = ROOT / "skill" / "findings"
if (FIND / "final_pairs.csv").exists() and (FIND / "evidence_table.csv").exists():
    fp = pd.read_csv(FIND / "final_pairs.csv"); ev = pd.read_csv(FIND / "evidence_table.csv")
    if len(fp) and len(ev):
        lab = [f"{names.get(r.compound_a, r.compound_a)} + {names.get(r.compound_b, r.compound_b)}" for r in fp.itertuples()]
        # Left panel: shared target genes SPLIT BY DIRECTION OF EFFECT. The bar length alone says nothing about
        # whether a pair gets stronger or weaker - only the colours do. Grey ("direction unknown") is drawn, not
        # hidden, because it is the main limitation of this project.
        DIRS = [("same", "both activate or both block", "#0072B2"),
                ("opposite", "one activates, one blocks", "#D55E00"),
                ("unknown", "direction not established", "#BBBBBB")]
        tg = ev[ev.level == "target"]
        counts = {d: tg[tg.direction == d].groupby("rank").size().reindex(fp["rank"], fill_value=0).values
                  for d, _, _ in DIRS}
        fig, axes = plt.subplots(1, 2, figsize=(11, 0.62 * len(fp) + 2.6), sharey=True,
                                 gridspec_kw={"width_ratios": [2.1, 1]})
        ax = axes[0]; left = [0] * len(fp)
        for d, lg, col in DIRS:
            v = counts[d]
            ax.barh(range(len(fp)), v, left=left, color=col, label=lg, height=0.65)
            for i, (x0, x1) in enumerate(zip(left, v)):
                if x1:
                    ax.text(x0 + x1 / 2, i, str(x1), va="center", ha="center", fontsize=8,
                            color="white" if d != "unknown" else "#333333")
            left = [a + b for a, b in zip(left, v)]
        ax.set_yticks(range(len(fp)), lab); ax.invert_yaxis()
        ax.set_title("Shared target genes, by direction of effect", fontsize=10, loc="left")
        ax.set_xlabel("number of shared target genes")
        ax.legend(frameon=False, fontsize=8, loc="lower right", ncol=1)
        # verdict printed at the end of each bar, so the figure answers the question in words as well
        for i, r in enumerate(fp.itertuples()):
            txt = str(getattr(r, "direction_verdict", "")).split(" (")[0]
            cavs = [c for c in (getattr(r, "direction_caveat", ""), getattr(r, "class_caveat", ""), getattr(r, "robustness_caveat", ""))
                    if isinstance(c, str) and c.strip()]
            bad = bool(cavs)
            if bad:
                txt += "  [" + ", ".join(c.split(":")[0] for c in cavs) + "]"
            ax.text(left[i] + 0.4, i, txt, va="center", fontsize=8,
                    color="#D55E00" if bad else "#333333", fontweight="bold" if bad else "normal")
        ax.set_xlim(0, max(left) * 1.75 if max(left) else 1)
        ax2 = axes[1]
        pw = ev[ev.level == "pathway"].groupby("rank").size().reindex(fp["rank"], fill_value=0).values
        ax2.barh(range(len(fp)), pw, color="#999999", height=0.65)
        for i, v in enumerate(pw):
            ax2.text(v, i, f" {v}", va="center", fontsize=8)
        ax2.set_title("Shared pathways (no direction)", fontsize=10, loc="left")
        ax2.set_xlabel("number of shared pathways"); ax2.set_xlim(0, max(pw) * 1.3 if max(pw) else 1)
        fig.suptitle("Fig. 3  Evidence behind each final pair, split by direction of effect",
                     x=0.01, ha="left", fontweight="bold")
        fig.tight_layout(); fig.savefig(OUT / "fig3_evidence_breakdown.png", dpi=300); plt.close(fig)

        # ---- Table 2
        t2 = pd.DataFrame({
            "rank": fp["rank"],
            "pair": lab,
            "classes": [f"{a} / {b}" for a, b in zip(fp.get("arm_a", ""), fp.get("arm_b", ""))],
            "score": fp["score"],
            "shared targets": fp["shared_targets"],
            "shared pathways": fp["shared_pathways"],
            "DBs": fp["n_sources_shared"],
            "same dir.": fp["dir_same"], "opposite": fp["dir_opposite"], "unknown": fp["dir_unknown"],
            "direction verdict": fp["direction_verdict"],
            "shared pharm. class": [s if isinstance(s, str) and s.strip() else "-"
                                    for s in fp.get("shared_pharm_classes", pd.Series([""] * len(fp)))],
            "literature": fp["literature_relation"],
        })
        md = ["", "Table 2. Final compound pairs. All rows are computational hypotheses, not validated",
              "interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction",
              "of effect could be established for both compounds; 'unknown' is the dominant category and is the",
              "main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were",
              "required to come from different source arms, but an arm is an administrative label, so a pair",
              "that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.",
              "", md_table(t2)]
        notes = [f"- **{r.pair_label}** - {c}" for r in fp.itertuples()
                 for c in (getattr(r, "direction_caveat", ""), getattr(r, "class_caveat", ""), getattr(r, "robustness_caveat", ""))
                 if isinstance(c, str) and c.strip()]
        if notes:
            md += ["", "**Caveats that must be repeated in the text:**", ""] + notes
        lits = []
        for r in fp.itertuples():
            note = getattr(r, "literature_note", "")
            if not (isinstance(note, str) and note.strip()):
                continue
            refs = getattr(r, "literature_refs", "")
            refs = f" [{refs}]" if isinstance(refs, str) and refs.strip() else ""
            lits.append(f"- **{r.pair_label}** ({r.literature_relation}, {r.literature_level}): {note}{refs}")
        if lits:
            md += ["", "**Literature checked for these pairs:**", ""] + lits
        (TAB / "table2_final_pairs.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        fp.to_csv(TAB / "table2_final_pairs.csv", index=False)
        print("fig3 + table2 written")
else:
    print("[skip] final_pairs.csv not frozen yet -> fig3 and table2 not created")
print("saved figures ->", OUT, "| tables ->", TAB)

# ---------------------------------------------------------------- Fig 5: individual differences (ClinPGx) - which gene variants matter for which compound
pg = D / "pgx_annotations.csv"
if pg.exists():
    P = pd.read_csv(pg); P["name"] = P.compound_id.map(dict(zip(final.compound_id, final.name)))
    rk = {"guideline": 0, "label": 1, "1A": 2, "1B": 2, "2A": 3, "2B": 3, "3": 4}
    P["r"] = [0 if t == "guideline" else 1 if t == "label" else rk.get(str(l), 9) for t, l in zip(P.record_type, P.level_of_evidence)]
    P = P[P.r <= 4]
    gl = ["CYP2D6", "CYP2C19", "CYP3A4", "CYP1A2", "CYP2B6", "UGT2B7", "ABCB1", "COMT", "OPRM1", "SLC6A4", "HTR2A", "DRD2"]
    M = P[P.gene.isin(gl)].groupby(["name", "gene"]).r.min().unstack().reindex(columns=gl)
    M = M.dropna(how="all"); M = M.loc[M.min(axis=1).sort_values(kind="stable").index]
    fig, ax = plt.subplots(figsize=(9.5, 0.34 * len(M) + 2.3))
    cols = {0: "#08306b", 1: "#2171b5", 2: "#6baed6", 3: "#9ecae1", 4: "#deebf7"}
    for i, (nm_, row) in enumerate(M.iterrows()):
        for j, g in enumerate(gl):
            v = row[g]
            if pd.notna(v): ax.add_patch(plt.Rectangle((j, len(M) - 1 - i), 0.92, 0.88, color=cols[int(v)]))
    ax.set_xlim(0, len(gl)); ax.set_ylim(0, len(M)); ax.set_xticks(np.arange(len(gl)) + 0.46); ax.set_xticklabels(gl, rotation=45, ha="left", fontsize=9)
    ax.xaxis.tick_top(); ax.set_yticks(np.arange(len(M)) + 0.44); ax.set_yticklabels(M.index[::-1], fontsize=9)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.tick_params(length=0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=cols[0], label="dosing guideline (CPIC / DPWG)"), Patch(color=cols[1], label="drug label mentions the gene"), Patch(color=cols[2], label="clinical annotation, high (1A-1B)"),
                       Patch(color=cols[3], label="clinical annotation, moderate (2A-2B)"), Patch(color=cols[4], label="clinical annotation, low (3)")], loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, frameon=False, fontsize=8.5)
    fig.suptitle("Fig. 5  Individual differences: genes whose variants change how a person responds to each compound", x=0.01, ha="left", fontsize=11.5, fontweight="bold")
    fig.text(0.01, 0.005, "Source: ClinPGx. Empty = no ClinPGx evidence (not 'no effect'). Illicit substances and pesticides are mostly absent from ClinPGx.", fontsize=7.5, color="#444")
    fig.tight_layout(rect=(0, 0.06, 1, 0.94)); fig.savefig(OUT / "fig5_pgx_matrix.png", dpi=300); plt.close(fig)
