"""Check a produced report draft against what the skill requires.

Run this on ANY draft - one written here, or one a reproduction run produced -
to see what is missing before trusting it:

    python experiment/check_report.py                         # checks report/report_draft.md
    python experiment/check_report.py path/to/other_draft.md

It reports, from the frozen data rather than from a hard-coded list:
  - every figure file that exists but is not inserted
  - whether Fig. 4 opens Results 5.3, as the spec requires
  - whether every figure is cited in the body text, not only inserted
  - whether each final pair and each mandatory caveat is written up
  - the body word count against the limit

Exit code is 1 when anything fails, so it can gate a build.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
LIMIT = 4000   # hard ceiling; the skill's target is 3,500 (SKILL.md 'COUNT')


def main(path):
    draft = pathlib.Path(path)
    if not draft.exists():
        print(f"no such draft: {draft}")
        return 1
    text = draft.read_text(encoding="utf-8")
    figs = sorted(p.name for p in (ROOT / "report" / "figures").glob("*.png"))
    # Match on the FILE NAME, whatever path leads to it. One run wrote every image as
    # "](C:\\Users\\...\\report\\figures\\fig1_selection_funnel.png)" - an absolute Windows path
    # with backslashes - and this check reported all eight figures missing from a report
    # that had all eight, in a .docx that rendered all eight. The path is still wrong, and
    # the next check is the one that says so.
    inserted = [m.rsplit("/", 1)[-1].rsplit("\\", 1)[-1]
                for m in re.findall(r"\]\(([^)]+?\.png)\)", text)]
    _abs = [m for m in re.findall(r"\]\(([^)]+?\.png)\)", text)
            if not m.startswith("figures/")]
    checks = []

    # 1b. and it is inserted with the relative path the spec asks for. An absolute path
    # off the writer's own machine builds here and nowhere else.
    checks.append(("figure paths are relative to the report", not _abs,
                   "all relative" if not _abs else f"absolute or odd: {_abs[:2]}"))

    # 1. every figure that exists is inserted exactly once
    for f in figs:
        n = inserted.count(f)
        checks.append((f"figure inserted: {f}", n == 1,
                       "missing" if n == 0 else ("inserted once" if n == 1 else f"inserted {n} times")))
    for f in set(inserted) - set(figs):
        checks.append((f"figure referenced but no such file: {f}", False, "file does not exist"))

    # 2. Fig. 4 has to open Results 5.3 (it is the map for the per-pair paragraphs)
    body = text
    if "fig4_pair_paths.png" in body and "### 5.3" in body:
        after = body.split("### 5.3", 1)[1]
        first_pair = after.find("**")
        fig6 = after.find("fig4_pair_paths.png")
        checks.append(("Fig. 4 opens Results 5.3", 0 <= fig6 < first_pair,
                       "yes" if 0 <= fig6 < first_pair else "not at the start of 5.3"))

    # 3. figures must be cited in the text, not only pasted in
    for num in ("1", "2", "3", "4", "5", "6"):
        cited = re.search(rf"(?:Fig\.|Figure)\s*{num}\b(?!\.\s)", re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text))
        checks.append((f"Fig. {num} cited in the body", bool(cited),
                       "cited" if cited else "inserted but never referred to"))

    # 3b. tables. Eight figures were checked; the three tables were not checked at all,
    # which is how 'Table PGx.' sat in the report as an unnumbered table for days.
    body_no_tables = re.sub(r'^\|.*$', '', text, flags=re.M)
    for num, must in (("1", "Database"), ("2", "rank"), ("3", "compound | gene")):
        # The label may be bolded on its own - '**Table 1.** Records ...' - as well as inside
        # a fully bold caption. The first form failed a run that had captioned all three.
        cap = re.search(rf'^\**Table {num}\.\**\s+\S', text, re.M)
        checks.append((f"Table {num} captioned", bool(cap),
                       "captioned" if cap else f"no line starting 'Table {num}.'"))
        cited = re.search(rf'Table {num}\b(?!\.\s)', body_no_tables)
        checks.append((f"Table {num} cited in the body", bool(cited),
                       "cited" if cited else "printed but never referred to"))
    # 3b2. writer notes leaking into the document. The skill files address the WRITER in
    # parentheses ('(section: Results 5.3, ...)'); one such note reached a finished report as
    # a heading, so look for the wording of every note that sits next to text meant to be copied.
    leaks = ('(section:', 'bonus item)', 'place it before', 'only if the data exist',
             'Fig. 4 first', 'COPY THE TABLE', 'do not edit)', 'fact sheet section')
    for lk in leaks:
        checks.append((f"no writer note {lk!r}", lk.lower() not in text.lower(),
                       "absent" if lk.lower() not in text.lower() else "instruction text printed in the report"))
    figlines = re.findall(r'^!\[(.*?)\]\((.*?)\)', text, re.M)
    uncapped = [f for a, f in figlines if not a.strip().startswith('Fig.') or len(a) < 40]
    checks.append(("every figure has a real caption", not uncapped,
                   f"{len(figlines)} captioned" if not uncapped else f"missing/short: {uncapped}"))

    checks.append(("no table called 'Table PGx'", "Table PGx" not in text,
                   "numbered" if "Table PGx" not in text else "caption it 'Table 3.' instead"))

    # 3d. multiplication written as '*'. methods_definitions.md forbids it (a markdown
    # renderer eats a bare asterisk as emphasis); the report had it anyway, so the same
    # operator appeared as '*' in one formula and 'x' in the next.
    star_ops = re.findall(r'[0-9A-Za-z_)]\s\*\s[0-9A-Za-z_(]', text)
    checks.append(("multiplication written as 'x', not '*'", not star_ops,
                   "consistent" if not star_ops else f"{len(star_ops)} '*' operators left"))

    # 3c. safety and sources. safety_and_sources.md lists wording that must not appear and a
    # disclaimer that must; nothing checked either, so a slip would have reached the professor.
    disc = re.search(r'computational hypotheses', text, re.I)
    checks.append(("mandatory disclaimer present", bool(disc),
                   "present" if disc else "no 'computational hypotheses' sentence"))
    for phrase in ('must not be used', 'antidote'):
        ok = phrase in text.lower()
        checks.append((f"disclaimer says '{phrase}'", ok, "present" if ok else "missing"))
    # banned wording. 'safe' and 'antidote' are banned as CLAIMS, so look for the claim shapes
    # rather than the bare word - the disclaimer itself has to say 'not validated antidotes'.
    banned = ('proves', 'dangerous mixture', 'recommended combination', 'we recommend',
              'is safe', 'are safe', 'proven interaction', 'as an antidote')
    for w in banned:
        n = len(re.findall(rf'\b{re.escape(w)}\b', text, re.I))
        checks.append((f"banned wording absent: '{w}'", n == 0,
                       "absent" if n == 0 else f"appears {n}x - safety_and_sources.md forbids it"))
    # every PMID cited in the body must be in the reference list
    # A writer that numbers its sections writes '## 8. References'; a literal find() for
    # '## References' missed it and silently skipped every check below this line.
    _rm = re.search(r'^#{1,3}\s*(?:\d+\.?\s*)?References\s*$', text, re.M | re.I)
    _ri = _rm.start() if _rm else -1
    if _ri > 0:
        _body, _refs = text[:_ri], text[_ri:]
        orphan = sorted(set(re.findall(r'PMID[: ]*(\d{6,9})', _body)) -
                        set(re.findall(r'PMID[: ]*(\d{6,9})', _refs)))
        checks.append(("every PMID cited is in the references", not orphan,
                       "all listed" if not orphan else f"missing from References: {orphan}"))
        # 3e. say it once (report_spec.md 'Say it once'): a statement repeated in every
        # section reads as padding, and this project is marked on keeping the report short.
        _prose = re.sub(r'^!\[.*?\]\(.*?\)\s*$', '', _body, flags=re.M)   # drop figure captions
        _prose = re.sub(r'^\**Table \d+\..*$', '', _prose, flags=re.M)    # drop table captions
        for _label, _pat, _cap in (
                ("the 'top 100' definition", r'top 100', 2),
                ("the hypothesis caveat", r'computational hypothes\w*', 3)):
            _n = len(re.findall(_pat, _prose, re.I))
            checks.append((f"{_label} is not repeated", _n <= _cap,
                           f"{_n}x" if _n <= _cap else
                           f"{_n}x in the body - report_spec.md allows {_cap}"))
        # 3e2. the scoring formulas must sit in a fenced block. Written into a sentence they are
        # set in body text and read as garble - the complaint a reader actually made. The builder
        # only applies the monospaced, indented treatment to fenced lines.
        _fenced = "\n".join(
            re.findall(r"^```.*?^```", text, re.M | re.S))
        for _name, _pat in (("wJaccard definition", r"wJaccard_L\(A,\s*B\)"),
                            ("IDF weight definition", r"w_X\(e\)"),
                            ("final score formula", r"score\s*=\s*0\.4")):
            _any = re.search(_pat, text)
            _in_fence = re.search(_pat, _fenced)
            checks.append((f"{_name} is in a fenced block", bool(_any and _in_fence),
                           "fenced" if _in_fence else
                           ("written into prose - it will render as body text" if _any
                            else "missing from the report")))
        # 3e3. three tables, no more. Five tables cost one run three extra pages.
        # Count the pipe-table BLOCKS the builder will turn into Word tables, not the captions:
        # a run can print five tables and label three.
        _blocks, _prev = 0, False
        for _l in _body.splitlines():
            _is = _l.lstrip().startswith("|")
            if _is and not _prev:
                _blocks += 1
            _prev = _is
        checks.append(("no more than three tables", _blocks <= 3,
                       f"{_blocks} tables" if _blocks <= 3 else
                       f"{_blocks} pipe tables - the project has three"))
        # 3f. access dates and URL maintenance belong to the reference list only.
        _dates = re.findall(r'accessed \d{4}|accessed \d{1,2} \w+|re-cited \(', _prose, re.I)
        checks.append(("no access date in the body", not _dates,
                       "none" if not _dates else f"{_dates[:3]} - the reference list carries these"))
        # 3g. the Table 2 footnote blocks pasted into the body as prose. Solar max printed
        # "Caveats." as a heading and copied all ten footnote lines underneath: 340 words,
        # the entire overrun of section 5.2. They are table rows and belong in the table.
        for _lbl, _pat in (("the 'Caveats.' block", r'^\**Caveats[.:]\s*\**$'),
                           ("the literature block", r'^\**Literature checked for these pairs')):
            _hit = re.search(_pat, _body, re.M | re.I)
            checks.append((f"{_lbl} is not pasted into the body", not _hit,
                           "absent" if not _hit else
                           "pasted as a heading - those lines are Table 2 footnotes"))
        # a run of lines that each open with "<pair> - " is the footnote list copied verbatim
        _rows = len(re.findall(r'^\**[A-Za-z0-9() +]+\**\s+[-–—]\s+(?:SHARED|SUBSTRATE|SAME MECHANISM|ROBUSTNESS|literature supports|no human study)',
                               _body, re.M | re.I))
        checks.append(("Table 2 footnote rows are not repeated as prose", _rows < 3,
                       f"{_rows} line(s)" if _rows < 3 else
                       f"{_rows} footnote lines copied into the body - state each in one sentence of your own"))

        # 3h. Table 2's own columns copied back out in front of each 5.3 paragraph. One run
        # opened all six with "(psychotropic / psychiatric; score 0.53; 16 shared targets,
        # 36 shared pathways; 0 same, 1 opposite, 15 unknown; ...)" - 150 words of Results
        # restating the row the reader had just read. Rank, score and verdict are allowed;
        # the counts are not.
        _dump = re.findall(r"\(\s*[^)]*\b\d+\s+shared\s+(?:targets|pathways)\b[^)]*\)", _body, re.I)
        checks.append(("Table 2's counts are not reprinted before the pair paragraphs", len(_dump) < 2,
                       f"{len(_dump)} paragraph tag(s)" if len(_dump) < 2 else
                       f"{len(_dump)} paragraphs open by restating the Table 2 row - keep rank, score "
                       f"and verdict, drop the counts"))
        # 3i. the verdict words must be defined before the reader meets them in Table 2,
        # not only in Limitations eleven pages later.
        # The window used to be 200 characters after the Table 2 caption, which the caption's
        # own length plus the caveat block already exceeds. What the rule is actually against
        # is defining the words ONLY in Limitations, eleven pages late, so that is what is
        # measured: the definition must land before the Limitations heading.
        _lim = _body.find("Limitations and counter-evidence")
        _def = re.search(r"(?:potentiation|attenuation)[^.]{0,200}?not\b[^.]{0,120}?"
                         r"(?:clinical toxicity|claims? about (?:clinical )?toxicity)", _body, re.I | re.S)
        checks.append(("the verdict words are defined before Limitations",
                       bool(_def) and (_lim < 0 or _def.start() < _lim),
                       "defined" if _def and (_lim < 0 or _def.start() < _lim) else
                       "'potentiation' / 'attenuation' are used before they are defined - say once, by "
                       "Table 2, that they describe the direction of shared targets, not clinical toxicity"))

    # 4. every frozen pair, and every caveat the freeze attached, is written up
    try:
        import pandas as pd
        fp = pd.read_csv(ROOT / "skill" / "findings" / "final_pairs.csv")
        low = text.lower()
        for r in fp.itertuples():
            a, b = r.pair_label.split(" + ")
            ok = a.split(" (")[0].lower() in low and b.split(" (")[0].lower() in low
            checks.append((f"pair written up: {r.pair_label}", ok, "present" if ok else "not mentioned"))
        for col, word in (("direction_caveat", "substrate"), ("class_caveat", "class"),
                          ("robustness_caveat", "hub")):
            need = fp[fp[col].fillna("").str.strip() != ""]
            if len(need):
                ok = word in low
                checks.append((f"{col} reaches the text", ok,
                               "present" if ok else f"no sign of it (looked for '{word}')"))
    except Exception as e:                                    # pandas missing, or the freeze moved
        checks.append(("final-pairs checks", False, f"could not run: {e}"))

    # 5. word budget, counted the way build_report.py counts it
    words, in_refs = 0, False
    for ln in text.split("\n"):
        t = ln.strip()
        # Same numbering trap as the References anchor above: a writer that numbers its
        # sections writes "## 8. References", and the whole reference list was then
        # counted as body words - 634 of them, enough to fail a report that passed.
        if re.match(r"^#{1,3}\s*(?:\d+\.?\s*)?References\s*$", t, re.I):
            in_refs = True
        # same exclusions as build_report.py: references, headings, images,
        # table rows and the "Table N." / "Figure N." caption lines
        if in_refs or not t or t.startswith(("#", "!", "|", ">")):
            continue
        if re.match(r"^\**(Table|Figure|Fig\.) S?\d+\.", t):
            continue
        words += len(t.split())
    checks.append((f"body under {LIMIT} words", words <= LIMIT, f"{words} words"))

    # 5b. The three Results subsections that actually run away. report_spec.md has capped
    # every section since the first version, but only the 4,000-word total was ever
    # measured, so a run could pass with 5.4 at 650 against 350 and sit exactly on 4,000:
    # one ceiling is a target, eleven are a shape. The three here are the ones a real run
    # overran by 204, 139 and 300 words while scoring 66/66; the rest were out by under 25
    # and are left to the spec, because a check per section is a check a writer stops
    # reading. Counted exactly like the body total above.
    sec_words, cur = {}, None
    for ln in text.split("\n"):
        t_ = ln.strip()
        m = re.match(r"^#{1,4}\s*(5\.\d)\b", t_)
        if m:
            cur = m.group(1); sec_words.setdefault(cur, 0); continue
        if t_.startswith("#"):
            cur = None; continue
        if cur is None or not t_ or t_.startswith(("!", "|", ">")):
            continue
        if re.match(r"^\**(Table|Figure|Fig\.) S?\d+\.", t_):
            continue
        sec_words[cur] = sec_words.get(cur, 0) + len(t_.split())
    for sec, cap in (("5.2", 460), ("5.3", 440), ("5.4", 350)):
        n = sec_words.get(sec)
        checks.append((f"{sec} under {cap} words", n is None or n <= cap,
                       "section not found" if n is None else
                       f"{n} words" + ("" if n <= cap else f" - report_spec.md caps it at {cap}")))

    bad = [c for c in checks if not c[1]]
    for name, ok, note in checks:
        print(f"  {'OK  ' if ok else 'FAIL'}  {name:<52}{note}")
    print(f"\n{len(checks) - len(bad)} passed, {len(bad)} failed   ({draft})")
    if bad:
        print("\nFAILED:")
        for name, _, note in bad:
            print(f"  - {name}: {note}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "report" / "report_draft.md"))
