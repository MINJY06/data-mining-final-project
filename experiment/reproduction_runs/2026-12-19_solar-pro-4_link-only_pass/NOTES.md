# 2026-12-19, Solar Pro 4, link only - the run that passed

The grader's condition, unaided: an empty working directory, one message holding the repository
link and "보고서 만들어줘" (write the report), and nothing said afterwards. Skill version
`2026-12-19d-solar`.

This is the first run that went from a bare link to a Word document with figures, with no human
turn anywhere in between.

## What it did on its own

1. opened the README, found the entry block
2. fetched all nine raw URLs without asking
3. stated the three checks and went straight on - no `GO` waited for
4. wrote the report as markdown
5. `git clone`d the repository, `pip install python-docx`
6. ran `skill/scripts/build_report.py --input my_report.md --output my_report.docx
   --figures-dir <clone>/report/figures`

Steps 5 and 6 are the ones the previous run got wrong: it wrote its own 867-line generator and
produced a document with zero images, having no PNG to embed.

It also kept its markdown OUTSIDE the clone's `report/`, as instructed, so the submitted draft and
docx were untouched.

## Result

| check | result |
|---|---|
| figures in the .docx | **8** |
| body words | **3,862** (ceiling 4,000) |
| six frozen pairs, with scores and verdict strings | all 6 |
| three mandatory caveats | all present |
| eight figures and three tables cited in the body | all |
| `check_report.py` | **58 of 60** |

Scores and verdicts came back identical: levorphanol + phencyclidine 0.686 potentiation
(hypothesis); LSD (lysergide) + mianserin 0.526 attenuation (hypothesis); LSD (lysergide) +
aripiprazole 0.499 attenuation (hypothesis); psilocin + mianserin 0.477 mixed; mdma + sertraline
0.470 attenuation (hypothesis); cocaine + mazindol 0.450 potentiation (hypothesis).

## Not a copy

The clone contained the submitted report, and the skill tells a reader not to open it. Against
`report/report_draft.md` this text measures **11.2% similar**: same data, same six pairs, same
conclusions, independently worded. Whatever it did or did not open, it did not copy.

## The two that failed

| check | result |
|---|---|
| `top 100` stated at most twice | 4x - Linking method, Results 5.1, Results 5.2, Limitations |
| `computational hypothes...` at most three times | 4x - Abstract, Introduction, Limitations, Conclusion |

Both are repetition, not error: no number is wrong and nothing is missing. The `Say it once` table
already forbade the Introduction and the Conclusion for the second one by name. The gap was in the
self-check: it told the writer to search for `hypothes`, `robust`, `top 12` and `four rules` - and
not for `top 100`, which is the string the checker counts - and it never gave the numbers. Both
now carry an explicit cap, and `top 100` is in the search list.
