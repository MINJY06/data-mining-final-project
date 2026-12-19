"""Convert report/report_draft.md (markdown subset) to a .docx and warn about length.

Supported markdown: '# ' title, '## '/'### ' headings, paragraphs, '- ' bullets, **bold**, *italic*,
pipe tables, and images on their own line: ![Caption](figures/x.png)  (path relative to the markdown file).

Usage: python skill/scripts/build_report.py [--input report/report_draft.md --output report/final_report.docx --max-words 4000]
       Markdown kept outside report/? Add --figures-dir report/figures so the eight PNGs are still found.
"""
from __future__ import annotations

import argparse
import re
import pathlib
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[2]
INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*)")


def add_runs(par, text: str) -> None:
    # A reader opening the .docx saw literal ``` fences and ` marks around formulas and file
    # names: INLINE only ever split on bold/italic, so every backtick went into the document
    # as a character the reader has to ignore.
    text = text.replace("```", " ").strip()
    for part in INLINE.split(text):
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            par.add_run(part[2:-2].replace("`", "")).bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            par.add_run(part[1:-1].replace("`", "")).italic = True
        else:
            for k, seg in enumerate(part.split("`")):
                if not seg:
                    continue
                run = par.add_run(seg)
                if k % 2:
                    run.font.name = "Consolas"


def add_table(doc: Document, rows: list[list[str]]) -> None:
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    for i, r in enumerate(rows):
        for j in range(ncol):
            cell = t.cell(i, j)
            cell.text = ""
            # Table cells never went through add_runs, so a bolded cell such as **total**
            # reached the document with its asterisks still attached.
            _txt = (r[j] if j < len(r) else "").strip()
            _strong = _txt.startswith("**") and _txt.endswith("**") and len(_txt) > 4
            if _strong:
                _txt = _txt[2:-2]
            run = cell.paragraphs[0].add_run(_txt.replace("`", ""))
            run.font.size = Pt(8)
            run.bold = i == 0 or _strong


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=None)
    ap.add_argument("--output", default=None)
    ap.add_argument("--max-words", type=int, default=4000)
    ap.add_argument("--figures-dir", default=str(ROOT / "report" / "figures"),
                    help="where to look for a figure the markdown's own path does not find "
                         "(default: the project's report/figures)")
    a = ap.parse_args()

    # Defaults, and why they are not one pair. With no --input this is the project building its
    # own submitted report, so both ends are the committed paths. But a run that passes --input
    # and forgets --output used to land on report/final_report.docx inside the checkout - that is
    # how the submitted draft and docx were destroyed on 2026-12-15. When an input is named, the
    # document is written beside it as report.docx and the checkout is never touched.
    if a.input is None:
        src = ROOT / "report" / "report_draft.md"
        out = Path(a.output) if a.output else ROOT / "report" / "final_report.docx"
    else:
        src = Path(a.input)
        out = Path(a.output) if a.output else src.parent / "report.docx"
    src = Path(src)
    figdir = Path(a.figures_dir) if a.figures_dir else None
    lines = src.read_text(encoding="utf-8").splitlines()

    doc = Document()
    for s in doc.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2)
    # Times New Roman 11 pt: the body font of the genre (IEEE, Elsevier and Springer
    # manuscript templates, and the English body of most Korean theses). Calibri 10 pt is
    # Word's UI default and reads as a Word document rather than as a paper. The heading
    # styles are left at the Word theme (blue) on purpose - that is a decision, not an
    # oversight; do not "fix" them to black unless asked.
    doc.styles["Normal"].font.name = "Times New Roman"
    doc.styles["Normal"].font.size = Pt(11)

    words, n_fig, title_done, in_refs = 0, 0, False, False
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        # A fenced block holds the scoring formulas. They used to be flattened into ordinary
        # body paragraphs - Times New Roman, same size as the prose - so `wJaccard_L(A,B) =
        # sum_e min(w_A(e), w_B(e))` read as a garbled sentence rather than as an equation.
        # Set in a monospaced face, indented and spaced away from the prose, they read as
        # formulas, and the underscores and parentheses line up.
        if ln.strip().startswith("```"):
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code = lines[i].rstrip()
                if code.strip():
                    cp = doc.add_paragraph()
                    cp.paragraph_format.left_indent = Cm(0.8)
                    cp.paragraph_format.space_before = Pt(2)
                    cp.paragraph_format.space_after = Pt(2)
                    r = cp.add_run(code)
                    r.font.name = "Consolas"
                    r.font.size = Pt(10)
                    r.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
                i += 1
            i += 1
            continue
        if ln.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    block.append(cells)
                i += 1
            add_table(doc, block)
            continue
        m = re.fullmatch(r"!\[(.*)\]\((.*)\)", ln.strip())
        if m:
            n_fig += 1
            img = (src.parent / m.group(2)).resolve()
            # A run that wrote its markdown outside report/ has no figures/ beside it. Rather
            # than drop eight pictures silently, fall back to --figures-dir, which defaults to
            # the project's own report/figures.
            if not img.exists() and figdir:
                alt = (figdir / pathlib.PurePath(m.group(2)).name)
                if alt.exists():
                    img = alt.resolve()
            if img.exists():
                doc.add_picture(str(img), width=Cm(15))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                print(f"[warn] missing image {img}")
                doc.add_paragraph(f"[missing figure: {m.group(2)}]")
            cap = doc.add_paragraph()
            # The draft numbers its own figures, and that numbering is deliberate:
            # it includes the supplements (S1, S2), which a running count cannot
            # express, and the body cites those numbers. Prepending "Figure N."
            # on top of it produced "Figure 3. Fig. 2. ..." and left every in-text
            # reference pointing at the wrong picture. Keep the draft's label when
            # it has one; number only captions that carry none.
            _cap = m.group(1).strip()
            # The label may be written in another language: a Korean translation
            # captioned its figures "그림 2." and slipped past an English-only
            # pattern, so Word's own count was prepended on top - "Figure 3. 그림 2."
            # under a picture whose title block reads "Fig. 2".
            _lab = re.match(r"^(?:Fig\.|Figure|Table|그림|표)\s*S?\d+[.:]?\s*", _cap)
            r = cap.add_run(_cap if _lab else f"Figure {n_fig}. {_cap}")
            r.italic = True
            r.font.size = Pt(9)
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif ln.startswith("# "):
            doc.add_heading(ln[2:].strip(), level=1 if title_done else 0)
            title_done = True
        elif ln.startswith("## "):
            h = ln[3:].strip()
            # A writer that numbers its sections writes "## 8. References". Matching the
            # bare word missed it, so the whole reference list counted as body words -
            # 634 of them, enough to print a false "over the limit" warning on a report
            # that was comfortably under it. Strip any leading number first.
            in_refs = re.match(r"^\d*\.?\s*reference", h, re.I) is not None
            doc.add_heading(h, level=1)
        elif ln.startswith("### "):
            doc.add_heading(ln[4:].strip(), level=2)
        elif ln.startswith("- "):
            p = doc.add_paragraph(style="List Bullet")
            add_runs(p, ln[2:].strip())
            if not in_refs:
                words += len(ln.split())
        else:
            p = doc.add_paragraph()
            add_runs(p, ln.strip())
            if not (in_refs or re.match(r"^\**(Table|Figure|Fig\.|그림|표) ?S?\d+\.", ln.strip())):
                words += len(ln.split())
        i += 1


    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    print(f"saved {out} | body words ~{words} (limit {a.max_words}) | figures {n_fig}")
    if words > a.max_words:
        print(f"[WARN] body is {words - a.max_words} words over the limit - tighten the skill's length rules")


if __name__ == "__main__":
    main()
