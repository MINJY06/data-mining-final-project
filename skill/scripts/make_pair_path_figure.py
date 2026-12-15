"""Fig. 6 - how each final pair is actually connected, link by link.

The other figures give each pair a NUMBER (a score, a rank, a count of shared
genes). None of them shows the thing the score is standing in for: the route
from one compound to the other. This figure draws that route.

    compound A  --(acts on)-->  shared target gene  <--(acts on)--  compound B
    compound A  --(inhibits)--> CYP enzyme --(metabolises)-->       compound B

Arrow shapes carry the direction of effect, which is the part of this project
that the score itself cannot express:

    --->   activates        (arrowhead)
    ---|   blocks           (bar)
    --->   releases         (dashed arrow: substrate/releaser, a different axis)
    ...    direction unknown

Everything is read from frozen outputs; nothing is typed in by hand:
    skill/findings/final_pairs.csv   the six pairs, scores, verdicts, caveats
    data/pair_direction_gene.csv     per (pair, gene) direction of each side
    data/profiles_enzymes.csv        inhibits / substrate_of per compound
    data/compounds_final.csv         compound id -> name

Run from the project root:  python skill/scripts/make_pair_path_figure.py
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA, OUT = ROOT / "data", ROOT / "report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"font.size": 10, "font.family": "DejaVu Sans"})

# direction -> (colour, line style, head style)
STYLE = {
    "activates": ("#1b7f3b", "-", "head"),
    "blocks":    ("#b3202c", "-", "bar"),
    "releases":  ("#1f5fa8", (0, (4, 2)), "head"),
    "unknown":   ("#9a9a9a", (0, (1, 2.4)), "none"),
}
C_ENZ = "#6a3d9a"      # metabolic route
C_PATH = "#777777"     # pathway route
MAX_ENZ_ROWS = 2       # keep the panel readable; the rest are counted in a note


def arrow(ax, x0, x1, y, direction, lw=1.9):
    """One link, drawn with the shape that matches its direction of effect."""
    colour, dash, head = STYLE[direction]
    if head == "head":
        ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=13,
                                     color=colour, lw=lw, linestyle=dash, shrinkA=0, shrinkB=0))
    else:
        ax.plot([x0, x1], [y, y], color=colour, lw=lw, linestyle=dash, solid_capstyle="butt")
        if head == "bar":                      # blunt end = blocks
            ax.plot([x1, x1], [y - 0.17, y + 0.17], color=colour, lw=lw + 0.5, solid_capstyle="butt")


def box(ax, x, y, w, h, text, fc, ec, fs=9, bold=False, tc="#111"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.04,rounding_size=0.12",
                                facecolor=fc, edgecolor=ec, linewidth=1.3))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", linespacing=1.25)


def wrap(name, width=13):
    if len(name) <= width:
        return name
    parts, line, out = name.split(), "", []
    for p in parts:
        if line and len(line) + 1 + len(p) > width:
            out.append(line); line = p
        else:
            line = f"{line} {p}".strip()
    out.append(line)
    return "\n".join(out)


def main():
    fp = pd.read_csv(ROOT / "skill" / "findings" / "final_pairs.csv")
    dg = pd.read_csv(DATA / "pair_direction_gene.csv")
    cf = pd.read_csv(DATA / "compounds_final.csv")
    enz = pd.read_csv(DATA / "profiles_enzymes.csv")
    id2name = dict(zip(cf.compound_id, cf.name))
    name2id = {v: k for k, v in id2name.items()}

    inhibits, substrate = {}, {}
    for r in enz.itertuples():
        (inhibits if r.relation == "inhibits" else substrate).setdefault(r.compound_id, set()).add(r.entity_symbol)

    panels = []
    for r in fp.itertuples():
        a_name, b_name = r.pair_label.split(" + ")
        aid, bid = name2id.get(a_name), name2id.get(b_name)

        rows = []   # (kind, label, dir_a, dir_b, note)
        sub = dg[dg.pair == r.pair_label]
        known = sub[sub.verdict != "unknown"]
        for g in known.itertuples():
            rows.append(("gene", g.gene, g.direction_a, g.direction_b,
                         "same direction" if g.verdict == "same direction" else g.verdict))
        n_unknown = len(sub) - len(known)
        if n_unknown:
            rows.append(("unknown", f"{n_unknown} more shared\ntarget genes",
                         "unknown", "unknown", "direction unknown"))

        # metabolic links, from the structured enzyme table (not from prose)
        elinks = []
        if aid and bid:
            for x, y, xn, yn in ((aid, bid, a_name, b_name), (bid, aid, b_name, a_name)):
                for e in sorted(inhibits.get(x, set()) & substrate.get(y, set())):
                    elinks.append((e, xn, yn, "inhibits"))
            for e in sorted(substrate.get(aid, set()) & substrate.get(bid, set())):
                elinks.append((e, a_name, b_name, "both substrates"))
        shown_e = elinks[:MAX_ENZ_ROWS]
        for e, xn, yn, kind in shown_e:
            rows.append(("enz", e, kind, xn, yn))
        rows.append(("path", f"{int(r.shared_pathways)} shared\npathways", None, None, None))
        panels.append((r, a_name, b_name, rows, elinks))

    ncol, nrow = 2, (len(panels) + 1) // 2
    # one grid row is as tall as its fuller panel needs; +2 covers heading and caveats
    ratios = [max(len(panels[i][3]) for i in (2 * g, 2 * g + 1) if i < len(panels)) + 2 for g in range(nrow)]
    HEAD_IN = 1.5                                 # inches reserved for title + legend
    fig_h = 0.60 * sum(ratios) + HEAD_IN
    fig = plt.figure(figsize=(15.4, fig_h))
    gs = fig.add_gridspec(nrow, ncol, height_ratios=ratios, hspace=0.16, wspace=0.07,
                          top=1 - HEAD_IN / fig_h, bottom=0.008, left=0.012, right=0.988)
    axes = [fig.add_subplot(gs[i // ncol, i % ncol]) for i in range(len(panels))]

    for k, (r, a_name, b_name, rows, elinks) in enumerate(panels):
        ax = axes[k]
        ax.set_xlim(0, 10); ax.axis("off")

        n = len(rows)
        PITCH0 = 1.3
        span = ratios[k // ncol] - 2                 # rows the taller twin shows
        top = PITCH0 * (span - 1) + 1.25
        ax.set_ylim(-1.5, top)
        ytop = top - 0.95
        PITCH = 1.3
        ys = [ytop - PITCH * i for i in range(n)]
        mid = (ys[0] + ys[-1]) / 2

        if len(ys) > 1:
            for xs in (2.35, 7.65):
                ax.plot([xs, xs], [min(ys), max(ys)], color="#c9d4e4", lw=1.1, zorder=0)
        box(ax, 1.25, mid, 2.15, 0.92, wrap(a_name), "#eef3fb", "#2b5c9b", fs=9.5, bold=True)
        box(ax, 8.75, mid, 2.15, 0.92, wrap(b_name), "#eef3fb", "#2b5c9b", fs=9.5, bold=True)

        for (kind, label, p1, p2, note), y in zip(rows, ys):
            xa0, xa1, xb0, xb1 = 2.35, 4.08, 5.92, 7.65
            if kind in ("gene", "unknown"):
                fc = "#ffffff" if kind == "gene" else "#f4f4f4"
                ec = "#b3202c" if note == "OPPOSITE" else ("#1b7f3b" if note == "same direction" else "#bbbbbb")
                arrow(ax, xa0, xa1, y, p1)
                arrow(ax, xb1, xb0, y, p2)
                box(ax, 5.0, y, 1.84, 0.78, label, fc, ec, fs=9 if kind == "gene" else 8, bold=(kind == "gene"))
                if note and kind == "gene":
                    ax.text(5.0, y - 0.58, note, ha="center", va="center", fontsize=7.0,
                            color=ec, fontweight="bold" if note == "OPPOSITE" else "normal")
            elif kind == "enz":
                e, xn, yn = label, p2, note
                box(ax, 5.0, y, 1.84, 0.78, e, "#f6f0fb", C_ENZ, fs=9, bold=True, tc=C_ENZ)
                left_is_a = (xn == a_name)
                if p1 == "inhibits":
                    # inhibitor --| enzyme --> the compound whose clearance changes
                    if left_is_a:
                        arrow(ax, xa0, xa1, y, "blocks"); ax.add_patch(FancyArrowPatch(
                            (xb0, y), (xb1, y), arrowstyle="-|>", mutation_scale=13, color=C_ENZ, lw=1.9))
                    else:
                        arrow(ax, xb1, xb0, y, "blocks"); ax.add_patch(FancyArrowPatch(
                            (xa1, y), (xa0, y), arrowstyle="-|>", mutation_scale=13, color=C_ENZ, lw=1.9))
                    lab = f"{xn.split(' (')[0]} inhibits it -> more {yn.split(' (')[0]}"
                else:
                    for x0, x1 in ((xa0, xa1), (xb1, xb0)):
                        ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=13,
                                                     color=C_ENZ, lw=1.9, linestyle=(0, (4, 2))))
                    lab = "both are substrates (competition)"
                ax.text(5.0, y - 0.58, lab, ha="center", va="center", fontsize=7.0, color=C_ENZ)
            else:
                for x0, x1 in ((xa0, xa1), (xb1, xb0)):
                    ax.plot([x0, x1], [y, y], color=C_PATH, lw=1.4, linestyle=(0, (1, 2.4)))
                box(ax, 5.0, y, 1.84, 0.78, label, "#f4f4f4", "#bbbbbb", fs=8, tc="#555")

        head = f"{r.rank}.  {r.pair_label}"
        ax.text(0.0, top - 0.2, head, ha="left", va="bottom", fontsize=11.5, fontweight="bold")
        verdict = r.direction_verdict.split(" (")[0]
        vcol = {"p": "#b3202c", "a": "#1b7f3b"}.get(verdict[0], "#8a6d1f")
        ax.text(10.0, top - 0.2, f"score {r.score:.3f}   |   {verdict}", ha="right", va="bottom",
                fontsize=9.5, color=vcol, fontweight="bold")

        notes = []
        if len(elinks) > MAX_ENZ_ROWS:
            notes.append(f"{len(elinks) - MAX_ENZ_ROWS} further enzyme link(s) not drawn")
        for c in ("direction_caveat", "class_caveat", "robustness_caveat"):
            v = getattr(r, c, "")
            if isinstance(v, str) and v.strip():
                notes.append(v.split(":", 1)[0].strip().lower())
        if isinstance(r.literature_relation, str) and r.literature_relation == "none":
            notes.append("no literature found for this exact pair")
        if notes:
            ax.text(0.0, -1.35, "caveats: " + "; ".join(notes) + " (see Table 2)",
                    ha="left", va="bottom", fontsize=7.4, color="#8a3d00", wrap=True)

    fig.text(0.012, 1 - 0.22 / fig_h, "Fig. 6  How each final pair is connected: the route from one compound to the other",
             va="top", ha="left", fontsize=13.5, fontweight="bold")
    leg = ("Link shape = direction of effect on that gene:   "
           "\u2192 activates      \u2014| blocks      \u21e2 releases (substrate/releaser)      "
           "\u22ef direction unknown       |       Purple = metabolic route (CYP enzyme)       |       Grey box = shared pathways\n"
           "A gene box outlined in GREEN means both compounds push that gene the same way, so their effects may ADD; RED means they push it\n"
           "opposite ways, so their effects may CANCEL. Grey boxes are counted, not resolved: for most shared genes the direction is unknown,\n"
           "which is why only a few links per pair carry a shape. Every verdict below is a hypothesis read off these links, not an observed outcome.")
    fig.text(0.012, 1 - 0.52 / fig_h, leg, va="top", fontsize=8.2, color="#333", linespacing=1.5)
    p = OUT / "fig6_pair_paths.png"
    fig.savefig(p, dpi=300)
    plt.close(fig)
    print("saved", p)


if __name__ == "__main__":
    main()
