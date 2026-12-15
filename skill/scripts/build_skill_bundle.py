"""Put the whole skill into ONE file that can be pasted into a chat window.

Why this exists. The reader we test with (Solar) has no access to the file
system: it only sees what is pasted into the message. So "read skill/SKILL.md"
is not a thing it can do, and any file left out of the paste simply does not
exist for it. Two reproduction runs in a row silently dropped Fig. 4 because
the instruction naming it was in a file that never reached the model.

This writes skill/SKILL_BUNDLE.md: every instruction file, in reading order,
with the version string at the top AND an end marker at the bottom, so a paste
that was truncated or stale can be detected instead of guessed at.

Run from the project root:  python skill/scripts/build_skill_bundle.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = ROOT / "skill"

# reading order: what the writer needs first comes first
PARTS = [
    "SKILL.md",
    "references/report_spec.md",
    "references/methods_definitions.md",
    "references/db_descriptions.md",
    "references/safety_and_sources.md",
    "references/project_record.md",
    "findings/fact_sheet.md",
    "findings/figure_captions.md",
]


def main():
    version = ""
    m = re.search(r"^## SKILL VERSION: (\S+)", (SKILL / "SKILL.md").read_text(encoding="utf-8"), re.M)
    if m:
        version = m.group(1)
    figs = sorted(p.name for p in (ROOT / "report" / "figures").glob("*.png"))

    out = [
        f"# SKILL BUNDLE - VERSION {version}",
        "",
        "This single file is the COMPLETE instruction set. You are reading it because you have no access",
        "to the project's files: everything you are allowed to use is below, and nothing else exists for you.",
        "",
        "Before you write anything, do these three things in your reply:",
        f"1. State the version: `SKILL VERSION: {version}`.",
        "2. Confirm you can see the line `=== END OF SKILL BUNDLE ===` at the very bottom. If you cannot,",
        "   the paste was cut off - say so and do NOT write the report, because the parts you need are missing.",
        f"3. List the {len(figs)} figure files named below. A finished report contains all {len(figs)}.",
        "",
        "The figure files that must each appear once in the report, inserted AND cited in the text:",
    ]
    for f in figs:
        out.append(f"  - figures/{f}")
    out += [
        "",
        "You cannot open these image files, and you are not expected to. Insert each one as a markdown image",
        f"line - `![Caption](figures/<name>.png)` - using the caption given for it in the figure-captions section",
        "at the end of this bundle. Writing the line IS inserting the figure; do not say a figure is unavailable.",
        "",
        "---",
        "",
    ]

    missing = []
    for rel in PARTS:
        p = SKILL / rel
        if not p.exists():
            missing.append(rel)
            continue
        out += [f"<!-- ===== BEGIN skill/{rel} ===== -->", "", p.read_text(encoding="utf-8").rstrip(), "",
                f"<!-- ===== END skill/{rel} ===== -->", "", "---", ""]

    out += [
        f"Bundle complete: {len(PARTS) - len(missing)} files, version {version}.",
        "",
        "=== END OF SKILL BUNDLE ===",
        "",
    ]
    text = "\n".join(out)
    dst = SKILL / "SKILL_BUNDLE.md"
    dst.write_text(text, encoding="utf-8")
    kb = len(text.encode("utf-8")) / 1024
    print(f"wrote {dst}")
    print(f"  {len(PARTS) - len(missing)} files, {kb:.1f} KB, ~{int(len(text) / 3.2):,} tokens, version {version}")
    if missing:
        print("  [warn] missing parts:", ", ".join(missing))
    write_chunks(text, version)


# 20 KB, not 34: a URL-fetch test on 2026-12-15 showed that the fetcher cut the 110 KB
# single-file bundle off at about 40,000 characters and silently handed the reader a MODEL
# SUMMARY of the rest. A part must stay well under that, because the summary is undetectable
# from inside - it reads like prose and the reader never learns it lost the numbers.
def write_chunks(text, version, target_kb=20):
    """Also write the bundle in paste-sized pieces.

    A chat box truncates a long paste silently, which is exactly the failure we
    are trying to stop. Splitting at '## ' boundaries keeps every section whole,
    and each piece tells the reader to wait rather than start on partial
    instructions.
    """
    lines = text.split("\n")
    limit = int(target_kb * 1024)
    chunks, cur, size = [], [], 0
    for ln in lines:
        b = len(ln.encode("utf-8")) + 1
        # only break where a new section starts, and only once the piece is full
        if cur and size + b > limit and (ln.startswith("## ") or ln.startswith("<!-- ===== BEGIN")):
            chunks.append(cur); cur, size = [], 0
        cur.append(ln); size += b
    if cur:
        chunks.append(cur)
    # a tiny tail is not worth a paste of its own
    if len(chunks) > 1 and len("\n".join(chunks[-1]).encode("utf-8")) < limit * 0.25:
        # NB: `chunks[-2] += chunks.pop()` looks equivalent and is not - the pop
        # shifts the index and the += mutates in place, which drops a whole chunk
        # and leaves two aliases of another. Keep this explicit.
        tail = chunks.pop()
        chunks[-1] = chunks[-1] + tail

    total = len(chunks)
    old = sorted(SKILL.glob("SKILL_BUNDLE_part*.md"))
    for f in old:
        f.unlink()
    if total < 2:
        print("  (fits in one paste; no parts written)")
        return
    for i, body in enumerate(chunks, 1):
        head = [f"# SKILL BUNDLE - VERSION {version} - PART {i} OF {total}", ""]
        if i < total:
            head += [f"STOP. This is part {i} of {total}. The instructions are incomplete until all {total} parts arrive.",
                     f"Reply with exactly `PART {i} OF {total} RECEIVED` and nothing else. Do NOT write the report yet,",
                     "do not summarise, do not comment on the content.", ""]
        else:
            head += [f"This is the LAST part ({i} of {total}). You now have the complete instruction set.",
                     "",
                     "Do NOT write the report yet. First reply with ONLY these three lines, so the paste",
                     "can be checked before you spend a long answer on a truncated instruction set:",
                     f"1. `SKILL VERSION: {version}`",
                     "2. the LAST line of THIS message, copied verbatim. (Do not answer from memory or from an",
                     "   earlier part: part 1 quotes the end marker in its own instructions, so saying you can",
                     "   'see' it proves nothing. Scroll to the bottom of this message and copy what is there.)",
                     "3. the eight figure file names listed in part 1, in order",
                     "",
                     "Then STOP and wait. Write the report only after the next message says `GO`.", ""]
        head += ["---", ""]
        dst = SKILL / f"SKILL_BUNDLE_part{i}of{total}.md"
        dst.write_text("\n".join(head + body), encoding="utf-8")
        print(f"  part {i}/{total}: {dst.name}  {len('\n'.join(body).encode('utf-8')) / 1024:.1f} KB")
        _kb = len('\n'.join(head + body).encode('utf-8')) / 1024
        if _kb > 30:
            print(f"  !! part {i} is {_kb:.1f} KB - over the ~30 KB a fetcher will take whole")


if __name__ == "__main__":
    main()
