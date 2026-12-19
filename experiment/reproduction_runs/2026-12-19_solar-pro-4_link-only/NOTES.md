# 2026-12-19, Solar Pro 4, link only

The first run under the grader's actual condition: an empty working directory, one message
holding the repository link and "보고서 만들어줘" (write the report), and nothing said afterwards.
Skill version `2026-12-19-solar`.

## What the model did, unaided

- opened the README and found the entry block
- fetched all nine raw URLs itself, without being asked and without asking
- stated the three checks: version string, `=== END OF SKILL BUNDLE ===`, eight figure names
- did NOT wait for a `GO` - it went straight on and wrote the report

Every one of those was a defect in an earlier run. The fetch behaviour had never been observed
before; it was the one thing the instructions could not guarantee.

## What it reproduced

All six frozen pairs, each written up: levorphanol + phencyclidine, LSD (lysergide) + mianserin,
LSD (lysergide) + aripiprazole, psilocin + mianserin, mdma + sertraline, cocaine + mazindol.
All three mandatory caveats reached the text. All eight figures captioned.

`check_report.py`: **53 of 60 passed.** The five failures:

| check | result |
|---|---|
| body under 4,000 words | 5,370 |
| Fig. 1 cited in the body | inserted, never referred to |
| Table 1 cited in the body | printed, never referred to |
| `top 100` definition stated at most twice | 3x |
| hypothesis caveat stated at most three times | 4x |

Per section, against the reference report: Results +1,130 words (5.4 ran 826 against 390, 5.3 ran
748 against 500, 5.2 ran 586 against 430), Data sources +390. Linking method came in UNDER the
reference length. Those two places are where the budget goes, and `SKILL.md` now says so with the
numbers, and asks for a count per section while writing rather than one pass at the end.

## The one real defect

Having no file system, the model had no PNG to embed. It wrote its own 867-line
`build_data_mining_report.py` and produced a `.docx` with **zero images**, the captions flattened
into ordinary sentences. The words were right and the document was unusable.

The script itself was not careless - its docstring says it inserts each figure "if the real file
exists under report/figures/, and otherwise leaves only the caption", which is what happened. The
mistake was upstream: in a link-only run the figures are not reachable at all, so building the
document is the wrong job to take on. Handing over markdown with image lines costs the model
nothing and lets `build_report.py` insert the real pictures in a checkout that has them.

Fixed in `2026-12-19c-solar`: the skill and the README entry block now say the deliverable is one
markdown document, that the PNGs are deliberately absent, that each figure is written as
`![Fig. N. <caption>](figures/<file>.png)`, and that `skill/scripts/build_report.py` - not the
writer - turns it into a `.docx`.

## Files here

- `model_wrote_this_builder.py` - the document builder the model wrote for itself, 867 lines with
  the report text hardcoded into it. Kept because it is the clearest evidence of the defect.
- `report.md` - the model's text, converted back to the markdown subset `build_report.py` reads,
  with the eight caption paragraphs restored as image lines. The content is the model's; only the
  form changed. Built through `build_report.py` it yields a document with all 8 images.

The model's own `.docx` was not kept: it was overwritten during the rebuild before anyone thought
to copy it aside. Its text survives in `report.md` and its generator in the script above.
