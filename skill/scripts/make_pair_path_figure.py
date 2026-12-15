"""Fig. 6 - the web of links that connects the two compounds of each final pair.

The other figures give each pair a NUMBER (a score, a rank, a count of shared
genes). None of them shows the thing the number stands for: every route that
runs from one compound to the other. This figure draws the whole web.

    compound A  ---  shared target gene  ---  compound B      (both act on it)
    compound A  ---  CYP enzyme          ---  compound B      (metabolic route)
    compound A  ---  shared pathway      ---  compound B      (outer ring)

Node positions come from a spring layout with the two compounds pinned left and
right, so the picture is a web rather than a ladder; pathway links are given a
weaker pull, which floats them to the outside and leaves the genes in the core.
The seed is fixed, so the same data always draws the same web.

Edge shape carries the direction of effect, which is the part of this project
that the score itself cannot express:

    --->   activates        (arrowhead)
    ---|   blocks           (bar)
    --->   releases         (dashed arrow: substrate/releaser, a different axis)
    ....   direction unknown

Everything is read from frozen outputs; nothing is typed in by hand:
    skill/findings/final_pairs.csv   the six pairs, scores, verdicts, caveats
    data/pair_direction_gene.csv     per (pair, gene) direction of each side
    data/profiles_enzymes.csv        inhibits / substrate_of per compound
    data/profiles_pathways.csv       enriched pathway terms per compound
    data/compounds_final.csv         compound id -> name

Run from the project root:  python skill/scripts/make_pair_path_figure.py
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, OUT = ROOT / "data", ROOT / "report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 10, "font.family": "DejaVu Sans"})

STYLE = {                       # direction -> (colour, dash, end marker)
    "activates": ("#1b7f3b", "-", "head"),
    "blocks":    ("#b3202c", "-", "bar"),
    "releases":  ("#1f5fa8", (0, (4, 2)), "head"),
    "unknown":   ("#b0b0b0", (0, (1, 2.2)), "none"),
}
C_ENZ, C_PATH, C_CPD = "#6a3d9a", "#c8c8c8", "#2b5c9b"
SEED = 7


def edge(ax, p0, p1, direction, lw=1.6, shrink=0.0):
    """One link, drawn with the shape that matches its direction of effect."""
    colour, dash, end = STYLE[direction]
    if end == "head":
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9, color=colour,
                                     lw=lw, linestyle=dash, shrinkA=0, shrinkB=shrink, zorder=2))
        return
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-", color=colour, lw=lw,
                                 linestyle=dash, shrinkA=0, shrinkB=shrink, zorder=1))
    if end == "bar":                                    # blunt end = blocks
        (x0, y0), (x1, y1) = p0, p1
        dx, dy = x1 - x0, y1 - y0
        n = (dx * dx + dy * dy) ** 0.5 or 1.0
        ux, uy = dx / n, dy / n
        bx, by = x1 - ux * shrink, y1 - uy * shrink     # sit just off the node
        ax.plot([bx - uy * 0.030, bx + uy * 0.030], [by + ux * 0.030, by - ux * 0.030],
                color=colour, lw=lw + 0.6, solid_capstyle="butt", zorder=2)


def wrap(name, width=13):
    if len(name) <= width:
        return name
    out, line = [], ""
    for p in name.split():
        if line and len(line) + 1 + len(p) > width:
            out.append(line); line = p
        else:
            line = f"{line} {p}".strip()
    out.append(line)
    return "\n".join(out)


def build(r, a_name, b_name, dg, inhibits, substrate, paths, name2id):
    """Every node that sits between the two compounds, with its link type."""
    aid, bid = name2id.get(a_name), name2id.get(b_name)
    nodes = []            # (key, kind, label, dir_a, dir_b, verdict)
    sub = dg[dg.pair == r.pair_label]
    for g in sub.itertuples():
        known = g.verdict != "unknown"
        nodes.append((f"g:{g.gene}", "gene", g.gene,
                      g.direction_a if known else "unknown",
                      g.direction_b if known else "unknown",
                      g.verdict if known else "unknown"))
    elinks = []
    if aid and bid:
        for x, y, xn, yn in ((aid, bid, a_name, b_name), (bid, aid, b_name, a_name)):
            for e in sorted(inhibits.get(x, set()) & substrate.get(y, set())):
                elinks.append((e, xn, yn, "inhibits"))
        for e in sorted(substrate.get(aid, set()) & substrate.get(bid, set())):
            elinks.append((e, a_name, b_name, "both substrates"))
    seen = set()
    for e, xn, yn, kind in elinks:
        if e in seen:
            continue
        seen.add(e)
        nodes.append((f"e:{e}", "enz", e, kind, xn, yn))
    shared_paths = sorted(paths.get(aid, set()) & paths.get(bid, set()))
    for t in shared_paths:
        nodes.append((f"p:{t}", "path", t, None, None, None))
    return nodes, len(shared_paths)


def main():
    fp = pd.read_csv(ROOT / "skill" / "findings" / "final_pairs.csv")
    dg = pd.read_csv(DATA / "pair_direction_gene.csv")
    cf = pd.read_csv(DATA / "compounds_final.csv")
    enz = pd.read_csv(DATA / "profiles_enzymes.csv")
    pw = pd.read_csv(DATA / "profiles_pathways.csv")
    name2id = dict(zip(cf.name, cf.compound_id))

    inhibits, substrate = {}, {}
    for r in enz.itertuples():
        (inhibits if r.relation == "inhibits" else substrate).setdefault(r.compound_id, set()).add(r.entity_symbol)
    paths = {}
    for r in pw.itertuples():
        paths.setdefault(r.compound_id, set()).add(r.entity_id)

    ncol, nrow = 2, (len(fp) + 1) // 2
    HEAD_IN = 1.55
    fig_h = 5.1 * nrow + HEAD_IN
    fig = plt.figure(figsize=(15.4, fig_h))
    gs = fig.add_gridspec(nrow, ncol, hspace=0.07, wspace=0.04,
                          top=1 - HEAD_IN / fig_h, bottom=0.006, left=0.008, right=0.992)

    for k, r in enumerate(fp.itertuples()):
        ax = fig.add_subplot(gs[k // ncol, k % ncol])
        ax.set_xlim(-1.42, 1.42); ax.set_ylim(-1.16, 1.05); ax.axis("off")
        a_name, b_name = r.pair_label.split(" + ")
        nodes, n_path = build(r, a_name, b_name, dg, inhibits, substrate, paths, name2id)

        G = nx.Graph()
        G.add_node("A"); G.add_node("B")
        for key, kind, *_ in nodes:
            G.add_node(key)
            w = 0.45 if kind == "path" else 1.0
            G.add_edge("A", key, weight=w); G.add_edge(key, "B", weight=w)
        pos = nx.spring_layout(G, pos={"A": (-1.0, 0.0), "B": (1.0, 0.0)},
                               fixed=["A", "B"], weight="weight", seed=SEED,
                               k=0.62, iterations=600)
        # the spring layout has no frame to respect, so fit it to the panel
        xs = [v[0] for v in pos.values()]; ys = [v[1] for v in pos.values()]
        sx = 1.07 / max(max(xs), -min(xs), 1e-6)
        sy = 0.84 / max(max(ys), -min(ys), 1e-6)
        pos = {k_: [v[0] * sx, v[1] * sy] for k_, v in pos.items()}

        # A spring layout knows nothing about label size, so the labelled nodes
        # pile up on the A-B axis. Push the boxes apart until they stop overlapping;
        # the compounds stay put and the pathway dots are left where they are.
        HALF = {"A": (0.250, 0.098), "B": (0.250, 0.098)}
        for key, kind, label, *_ in nodes:
            if kind == "enz":
                HALF[key] = (0.158, 0.050)
            elif kind == "gene":
                HALF[key] = (0.014 * len(label) + 0.040, 0.048)
        movable = [k_ for k_ in HALF if k_ not in ("A", "B")]
        for _ in range(260):
            moved = False
            keys = list(HALF)
            for i in range(len(keys)):
                for j in range(i + 1, len(keys)):
                    ka, kb = keys[i], keys[j]
                    if ka in ("A", "B") and kb in ("A", "B"):
                        continue
                    (xa, ya), (xb, yb) = pos[ka], pos[kb]
                    ox = HALF[ka][0] + HALF[kb][0] - abs(xa - xb)
                    oy = HALF[ka][1] + HALF[kb][1] - abs(ya - yb)
                    if ox <= 0 or oy <= 0:
                        continue
                    moved = True
                    # separate along whichever axis needs the smaller shove
                    if oy <= ox:
                        d = (oy / 2 + 0.004) * (1 if ya >= yb else -1)
                        if ka in movable: pos[ka][1] += d
                        if kb in movable: pos[kb][1] -= d
                    else:
                        d = (ox / 2 + 0.004) * (1 if xa >= xb else -1)
                        if ka in movable: pos[ka][0] += d
                        if kb in movable: pos[kb][0] -= d
            if not moved:
                break
        for k_ in movable:
            pos[k_][0] = min(max(pos[k_][0], -1.38 + HALF[k_][0]), 1.38 - HALF[k_][0])
            pos[k_][1] = min(max(pos[k_][1], -0.96), 0.94)

        # links first, so the node boxes sit on top of them
        for key, kind, label, d1, d2, verdict in nodes:
            p, pa, pb = pos[key], pos["A"], pos["B"]
            if kind == "gene":
                edge(ax, pa, p, d1, shrink=0.055)
                edge(ax, pb, p, d2, shrink=0.055)
            elif kind == "enz":
                if d1 == "inhibits":
                    src, dst = (pa, pb) if d2 == a_name else (pb, pa)
                    edge(ax, src, p, "blocks", shrink=0.055)
                    ax.add_patch(FancyArrowPatch(p, dst, arrowstyle="-|>", mutation_scale=10,
                                                 color=C_ENZ, lw=1.7, shrinkA=10, shrinkB=12, zorder=2))
                else:
                    for q in (pa, pb):
                        ax.add_patch(FancyArrowPatch(q, p, arrowstyle="-|>", mutation_scale=9, color=C_ENZ,
                                                     lw=1.5, linestyle=(0, (4, 2)), shrinkA=0, shrinkB=10, zorder=2))
            else:
                for q in (pa, pb):
                    ax.add_patch(FancyArrowPatch(q, p, arrowstyle="-", color=C_PATH, lw=0.7, zorder=0))

        # nodes
        for key, kind, label, d1, d2, verdict in nodes:
            x, y = pos[key]
            if kind == "path":
                ax.plot([x], [y], "o", ms=3.4, color="#d8d8d8", mec="#bdbdbd", mew=0.5, zorder=3)
            elif kind == "enz":
                ax.add_patch(FancyBboxPatch((x - 0.145, y - 0.040), 0.29, 0.080,
                                            boxstyle="round,pad=0.012,rounding_size=0.02",
                                            fc="#f6f0fb", ec=C_ENZ, lw=1.2, zorder=4))
                ax.text(x, y, label, ha="center", va="center", fontsize=7.4, color=C_ENZ,
                        fontweight="bold", zorder=5)
            else:
                ec = {"same direction": "#1b7f3b", "OPPOSITE": "#b3202c"}.get(verdict, "#c0c0c0")
                known = verdict in ("same direction", "OPPOSITE")
                w = 0.028 * len(label) + 0.055
                ax.add_patch(FancyBboxPatch((x - w / 2, y - 0.038), w, 0.076,
                                            boxstyle="round,pad=0.010,rounding_size=0.02",
                                            fc="#ffffff" if known else "#fafafa",
                                            ec=ec, lw=1.5 if known else 0.8, zorder=4))
                ax.text(x, y, label, ha="center", va="center", fontsize=7.6 if known else 6.6,
                        color="#111" if known else "#777",
                        fontweight="bold" if known else "normal", zorder=5)

        for key, name in (("A", a_name), ("B", b_name)):
            x, y = pos[key]
            ax.add_patch(FancyBboxPatch((x - 0.235, y - 0.088), 0.47, 0.176,
                                        boxstyle="round,pad=0.016,rounding_size=0.035",
                                        fc="#e8effb", ec=C_CPD, lw=2.0, zorder=6))
            ax.text(x, y, wrap(name, 12), ha="center", va="center", fontsize=9.2,
                    fontweight="bold", color="#10264a", zorder=7, linespacing=1.1)

        verdict = r.direction_verdict.split(" (")[0]
        vcol = {"p": "#b3202c", "a": "#1b7f3b"}.get(verdict[0], "#8a6d1f")
        ax.text(-1.40, 1.00, f"{r.rank}.  {r.pair_label}", ha="left", va="top",
                fontsize=11.5, fontweight="bold")
        ax.text(1.40, 1.00, f"score {r.score:.3f}   |   {verdict}", ha="right", va="top",
                fontsize=9.5, color=vcol, fontweight="bold")
        n_known = sum(1 for nd in nodes if nd[1] == "gene" and nd[5] in ("same direction", "OPPOSITE"))
        n_gene = sum(1 for nd in nodes if nd[1] == "gene")
        ax.text(-1.40, -1.02, f"{n_gene} shared target genes ({n_known} with a known direction)   |   "
                              f"{n_path} shared pathways (small grey dots)", ha="left", va="top",
                fontsize=7.6, color="#555")
        notes = []
        for c in ("direction_caveat", "class_caveat", "robustness_caveat"):
            v = getattr(r, c, "")
            if isinstance(v, str) and v.strip():
                notes.append(v.split(":", 1)[0].strip().lower())
        if isinstance(r.literature_relation, str) and r.literature_relation == "none":
            notes.append("no literature found for this exact pair")
        if notes:
            ax.text(-1.40, -1.10, "caveats: " + "; ".join(notes) + " (see Table 2)",
                    ha="left", va="top", fontsize=7.4, color="#8a3d00")

    fig.text(0.008, 1 - 0.22 / fig_h, "Fig. 6  The web of links between the two compounds of each final pair",
             va="top", ha="left", fontsize=13.5, fontweight="bold")
    leg = ("Every node is something BOTH compounds reach: a shared target gene (box), a CYP enzyme (purple), "
           "or a shared pathway (small grey dot). Link shape = direction of effect on that gene:\n"
           "→ activates      —| blocks      ⇢ releases (substrate/releaser)      ⋯ direction unknown.   "
           "A gene box outlined in GREEN means both compounds push it the same way, so their effects may ADD; RED means they push it\n"
           "opposite ways, so their effects may CANCEL; a pale box means the direction is unknown on at least one side, which is the "
           "case for most shared genes. Every verdict is a hypothesis read off these links, not an observed outcome.")
    fig.text(0.008, 1 - 0.54 / fig_h, leg, va="top", fontsize=8.2, color="#333", linespacing=1.5)
    p = OUT / "fig6_pair_paths.png"
    fig.savefig(p, dpi=300)
    plt.close(fig)
    print("saved", p)


if __name__ == "__main__":
    main()
