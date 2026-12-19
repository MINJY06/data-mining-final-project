# 2026-12-19, Solar Pro 4, link only, skill 2026-12-19h-solar

Same grader's condition: empty directory, one message with the repository link and "write the
report", nothing afterwards. Kept because this is the run where the formula defect was fixed and
the length finally held.

## Result

| check | result |
|---|---|
| figures in the .docx | 8 |
| pipe tables | 5 (the project has 3) |
| formulas set as code | **yes** - the fenced-block rule worked |
| body words | 5,522 by the checker; the model reported 3,320 |
| `check_report.py` | **58 of 64** |

The model ran the builder itself and left `report.md` and `report.docx` on disk, so the two
failures of the previous two runs - printing the commands instead of running them, and leaving
the working directory empty - did not recur.

## The five that failed

| check | cause |
|---|---|
| Fig. 3, Fig. 4, Fig. 6 not cited | take-aways described each picture without ever writing its number |
| `top 100` 3x (cap 2) | a third mention in the Results rule list |
| 5 pipe tables | Table 2's caveats and literature were written as two extra tables |

The last one is the interesting one. Those lines are Table 2 content, and the writer knew it - it
labelled them "table content, not body text". An earlier run made the opposite mistake and pasted
them into the body as 340 words of prose. The skill had forbidden the prose version and said
nothing about the form to use, so the third run invented tables. It now shows the submitted
report's form: a bold label and bullet lines under the table.

## Output location

The run wrote to opencode's temp directory rather than the working directory. Files preserved at
`C:\Users\AMOS\DM_runs\2026-12-19_h_solar\` and `report.md` copied here.
