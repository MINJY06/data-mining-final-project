# Reproduction runs

A reproduction run hands the **submitted skill and nothing else** to a model and asks it to
write the English report, then checks what came back against the frozen findings. It is the
evidence for the one claim a reader cannot check by reading the report: that the report follows
from `skill/`, rather than `skill/` having been written around a report somebody produced first.

Make one with:

```powershell
$env:UPSTAGE_API_KEY = "<your key>"
python experiment/reproduce_report.py
```

No key? `--dry-run` hashes the inputs without calling anything, and
`--verify <run>/run.json` re-checks a stored run offline. See the top of
`experiment/reproduce_report.py`.

Each run writes its own folder here:

| file | what it is |
|---|---|
| `report.md` | what the model wrote, untouched |
| `handshake.md` | the model's reply to the bundle's three self-checks, before it was told GO |
| `run.json` | model id and snapshot, UTC timestamps, `reasoning_effort`, skill version, every input file with its SHA-256, token usage, and the verification result |

`run.json` never contains the API key. The key is read from the environment, sent in one TLS
header and not retained; `"api_key_recorded": false` records that.

**Output never goes into `report/`.** The 2026-12-15 run overwrote `report/report_draft.md` and
the submitted `.docx` with its own draft and they had to be recovered from git (attempt_log row 28).
`reproduce_report.py` refuses a `--output-dir` under `report/`.

## What is verified

`reproduce_report.py` reports four things, and exits non-zero if either of the first two fails:

- **final pairs** - each of the six frozen pairs, its score and its verdict string present in the
  text. The verdicts are `potentiation (hypothesis)` / `attenuation (hypothesis)`, so this also
  checks the hedge survived.
- **check_report.py** - the project's own 60 checks: figures inserted and cited, mandatory
  caveats present, disclaimer present, banned wording absent, body under 3,500 words.
- figures inserted, and body word count.

## Runs so far

Runs before 2026-12-19 predate this folder's format. For those, the output was kept only for
run 2; for the rest, what is recorded below is quoted from the commit that fixed what the run
found, and **the model's own text was not retained**. That gap is the reason `run.json` exists.

| # | date | model | kept here | what reproduced | what it broke |
|---|---|---|---|---|---|
| 26 | 2026-12-15 | a reader given only `skill/` (not Solar) | no | the six pairs, the conclusion, the banned-results list | 14 contradictions, 10 ambiguities, 10 unmet instructions; the skill was not self-contained (fixed: `build_fact_sheet.py` now copies 13 files into `skill/sources/`) |
| 2 | 2026-12-15 | a fresh reader given only `skill/` (not Solar) | `run2_2026-12-15_draft.md` | the six pairs with their scores and verdicts, identical | inserted SEVEN figures, silently dropping Fig. 6; overwrote the submitted draft |
| 8 | 2026-12-16 | **Solar Pro 4** (via opencode), 9 parts pasted, 213,119 chars, reasoning variant `high` | no - output not retained | all six pairs with their scores (0.686 / 0.526 / 0.499 / 0.477 / 0.470 / 0.450), the verdicts, and the PMID set: nine PMIDs, none invented | 7,926 words against 3,500; eight images with no figure number; `(fact sheet section 16)` printed in the report; literature lines opened `(none, none found)`; Fig. S1 dropped and Table 3 never cited. Commit `e1397e7` |
| 9 | 2026-12-16 | **Solar Pro 4**, same conditions | no - output not retained | the handshake worked: it stopped after the three self-checks and waited for GO. All eight figures present and numbered; the caveat block clean; 7,926 -> 5,109 words | 5,109 words still over 3,500, Results 3,293 against its 1,400 cap; `(fact sheet section 16)` returned from our own instruction prose; Table 3 printed and never cited. Commit `f7e07b2` |

| 10 | 2026-12-19 | **Solar Pro 4**, link only, empty directory | `2026-12-19_solar-pro-4_link-only/` | fetched all nine URLs unaided, no `GO` needed, all six pairs with caveats, eight figures captioned, 53/60 checks | built its own `.docx` and shipped it with ZERO images (no PNG reachable); 5,370 words against the 4,000 ceiling. Both fixed in `2026-12-19c-solar` |

| 11 | 2026-12-19 | **Solar Pro 4**, link only, empty directory, `2026-12-19d-solar` | `2026-12-19_solar-pro-4_link-only_pass/` | **the whole thing**: nine URLs fetched unaided, no `GO`, markdown written, repository cloned, `build_report.py` run - a .docx with 8 figures and 3,862 words. Six pairs with scores and verdicts, three caveats, 58/60. 11.2% similar to the submitted draft | `top 100` stated 4x (cap 2) and `computational hypothes` 4x (cap 3). Repetition only; both caps now written as numbers in the self-check |

| 12 | 2026-12-19 | **Solar Pro 4**, link only, `2026-12-19h-solar` | `2026-12-19_solar-pro-4_link-only_h/` | formulas set as code at last, builder run by the model, files left on disk, 8 figures | 58/64: Fig. 3/4/6 uncited, `top 100` 3x, and 5 pipe tables - Table 2's caveats written as two extra tables |

Run numbers 26 and 2 are the rows they occupy in `experiment/attempt_log.md`; 8 to 12 are the
reproduction-test numbers the commits give them (run 10 is attempt_log row 32, run 11 row 33). The two numbering schemes were never reconciled
and are left as they were written.

## Reading a result

A run that reproduces 6/6 pairs but fails `check_report.py` is **not** a failed reproduction. The
six pairs, the scores and the verdicts are the finding; word budget, figure numbering and caveat
formatting are the writer following instructions. Both Solar runs above reproduced the finding
exactly and failed on the budget, which is why the fixes went into `skill/`, not into the data.
