"""Put the whole skill into ONE file that can be pasted into a chat window.

Why this exists. The reader we test with (Solar) has no access to the file
system: it only sees what is pasted into the message. So "read skill/SKILL.md"
is not a thing it can do, and any file left out of the paste simply does not
exist for it. Two reproduction runs in a row silently dropped Fig. 6 because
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


if __name__ == "__main__":
    main()
