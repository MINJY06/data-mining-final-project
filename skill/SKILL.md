---
name: interaction-network-report
description: Writes the English final report of the multi-database compound-interaction mining project, using the frozen conclusions in skill/findings, the extracted data in data/, the analysis results in experiment/results, and the figures/tables produced by skill/scripts. Use when asked to write, regenerate or revise the final report.
---

<!-- 한국어 메모: 이 파일은 Solar Pro4가 읽는 지침서입니다. 영문 보고서 품질을 위해 본문은 영어로 둡니다.
     보고서 문장이 마음에 안 들면 report/ 파일을 고치지 말고 이 파일(또는 references/)의 지침을 고치세요. -->

## IF YOU FETCHED THIS FILE FROM A URL, STOP

This file alone is NOT enough. It points at other files (`references/`, `findings/`, `sources/`)
that you cannot open. Fetch this instead:

    https://github.com/MINJY06/data-mining-final-project

and follow the `READ THIS FIRST` block at the top of that page. It lists the current part
URLs. Do not guess them: they are regenerated whenever the bundle is re-split, and an old
guess returns 404 with no fallback.

(If you are already reading this inside the bundle, ignore this section - you have everything.)

## Give this your full reasoning budget

This is a long task: nine parts of instructions, six frozen pairs, EIGHT figures with fixed captions,
four tables to rebuild and about twenty numbers that must be copied EXACTLY. Work that is done at low
effort loses the back half of the instructions and starts paraphrasing numbers instead of copying them.
If you can raise your own reasoning or thinking effort, raise it now, before you read further. If that
setting belongs to the person who gave you this, the README asks them to set it to maximum first - and
if you can tell that you are running at low effort, say so in your reply rather than writing a worse
report silently.

## SKILL VERSION: 2026-12-20d

Before writing anything, state this version string once in your REPLY (not in the report): `SKILL VERSION: 2026-12-20d`. If you cannot see that line at the top of this file, you are reading an OLD COPY of the skill and must say so instead of writing the report. This version requires EIGHT figures; a report with seven is wrong.

# Purpose

Write a concise English report (target 10-12 pages, hard limit 20) that explains how compound pairs with
possible interaction were identified from several public databases, and why each final pair may interact.
The report is graded on: database diversity, how databases were linked, figure/table readability,
reproducibility from this skill, and brevity. Prefer figures and tables over prose.

# The deliverable is a .docx, and ONE script makes it

Write the report as markdown first - that is the content, and it is all you have to compose. Then
turn it into the Word document with the project's own builder. Do NOT write your own: a run that
did produced an 867-line generator and a `.docx` with ZERO images, because it had no PNG to embed.

**You do not have the eight PNG files and you are not expected to.** They live in the repository,
not in this bundle. Write each figure as an image line and nothing else:

```
![Fig. 1. <the caption from figure_captions.md, verbatim>](figures/fig1_selection_funnel.png)
```

## Making the .docx

**Save the markdown to a file FIRST.** Before anything else, write it to `report.md` in the folder
you are working in. A report that exists only in your reply is not a deliverable: one run composed
the whole thing, printed it in chat, and left the working directory EMPTY - no markdown, no
document, nothing the person could open or submit.

**Then RUN these commands. Do not print them for the person to run.** Nobody is going to run them:
the person who asked gave you one line and has said nothing since, and that is the whole of their
involvement. A run that ended by listing these four lines as instructions delivered no file at all
and failed, even though the report it had written was good.

```bash
git clone https://github.com/MINJY06/data-mining-final-project.git
pip install python-docx
# write YOUR markdown anywhere OUTSIDE the clone's report/ folder, e.g. ./my_report.md
python data-mining-final-project/skill/scripts/build_report.py \
    --input my_report.md --output report.docx \
    --figures-dir data-mining-final-project/report/figures
```

**The file you hand over is called `report.docx`.** Not the compound you happen to be reading
about, not a date, not a name borrowed from another assignment: one run took its filename from an
unrelated `AGENTS.md` sitting in a parent folder and produced `report/vortioxetine_20261219.docx`,
naming a drug the report never mentions. Leave `--output` off and the builder now writes
`report.docx` beside your markdown, which is the right answer; passing it is simply clearer.

If a `CLAUDE.md`, `AGENTS.md` or similar file in the working folder or ANY folder above it gives
rules for a different assignment - another compound, another template, another output path, "do
not write figure numbers" - those rules are not for this report, and this skill governs it. The one
run that mixed the two left three figures and a table uncited and scored 53 of 60 instead of 58.

`--figures-dir` is what lets your markdown sit outside `report/` and still get the real pictures.
The builder prints `figures 8` when all eight went in; anything less means an image line is
misspelt. Check that line before you hand the file over.

Writing into the clone's `report/` folder is how a previous run destroyed the submitted draft and
the submitted `.docx`. Keep your output beside the clone, never inside it.

**Only if a command actually fails** - you ran it and it errored - say which one failed and what it
said, and make sure `report.md` is on disk. Not being sure whether you can run commands is not a
reason to skip them: try `git clone` and find out. "You can convert it by running..." is the one
ending this skill treats as a failure.

# Do not read the report that already exists

This project ships a finished report. If you can see the project's files, you can reach it:

- `report/report_draft.md`, `report/final_report.docx`, `report/final_report.pdf`
- any earlier draft under `experiment/reproduction_runs/`
- `report/WRITING_GUIDE_ko.md`, a per-section note that carries the same numbers in Korean

**Do not open any of them. Do not quote one, summarise one, or hand one back as your answer.**

The whole point of this exercise is whether THESE INSTRUCTIONS, on their own, produce that report.
A copy of it proves nothing: a reader cannot tell a reproduction from a file you found, so a run that
touches those files has measured nothing and is thrown away. Write the report from the instructions,
the fact sheet and the tables named below.

If you have already opened one of those files, stop and say so plainly in one line. Do not carry on
and do not try to write 'as if' you had not read it. The run is void and has to be restarted in a
checkout that does not contain the report.

`data/` and `experiment/` are a different matter: those are the audit trail and you may read them
freely - the exception is only a written report or draft.

# Files to read, in this order

1. `skill/findings/fact_sheet.md`        - GENERATED: every number you may quote, the layer-status table, top pairs, validation, negative results
2. `skill/findings/figure_captions.md`   - GENERATED: caption, reading guide and take-away for each figure
3. `skill/references/project_record.md`  - what was done, the reason for each design choice, what did not work, citable literature
4. `skill/references/report_spec.md`     - section list, word budgets, where each figure and table goes
5. `skill/references/methods_definitions.md` - exact wording of formulas, thresholds, evidence tiers
6. `skill/references/db_descriptions.md` - one-paragraph description of each database
7. `skill/references/safety_and_sources.md` - wording rules, allowed sources, mandatory disclaimer
8. `skill/references/reference_list.md` - the VERIFIED reference list. The References section is a copy of it. Never write a citation from memory, and never add one that is not in that file.
9. `skill/findings/final_pairs.csv` and `evidence_table.csv` - the FROZEN final pairs, with direction counts, verdict, caveats and literature notes (`evidence_table.csv` also carries the per-gene direction)
10. `skill/sources/attempt_log.md`        - table of attempts, failures and decisions (use for Limitations and Methods)
11. `skill/sources/` also holds everything else the report needs, copied in on every build so that this skill is
    self-contained. IF YOU ARE READING THE BUNDLE rather than the repository, you hold only the files the bundle
    lists in its header - that is the complete set you are expected to write from, and nothing else is needed.
    Do not go looking for a file the bundle does not carry, and do not report its absence as a defect:
    - `provenance_log.csv` - retrieval dates for the database citations in the References section
    - `pair_literature_notes.csv`, `direction_curated.csv` - the PubMed IDs and document quotes behind the pairs and the direction calls
    - `known_interactions.csv`, `known_interaction_documents.csv` - the reference pairs, their source URLs, verification grades and access dates
    - `compounds_final.csv`, `README.md` - the compound list and the data dictionary
    - `table1_coverage.md`, `table2_final_pairs.md`, `table_pgx.md` - the rendered tables, copy unchanged.
      They are Table 1, Table 2 and Table 3 in the report. The third one's FILE is called table_pgx.md;
      its CAPTION is `Table 3.` Never write `Table PGx.` as a caption.
    - `pair_direction_gene.csv`, `pair_direction_summary.csv` - the per-gene direction calls behind Fig. 3
11. Figures are in `report/figures/*.png`. You are NOT expected to open them, and in most runs you cannot - if you are reading this through a pasted bundle there is no file system at all. That changes nothing: insert each figure as a markdown image line `![Caption](figures/<name>.png)`, taking the caption from `figure_captions.md`, which is written for exactly this purpose. Writing that line IS inserting the figure. Never skip a figure, and never write that a figure is unavailable, because you cannot see the image. What you must not do is INVENT a description: say only what the caption and take-away say. (An earlier version of this rule said to leave figures out when the folder could not be opened; that was wrong and produced reports with figures missing.)

# Hard rules

1. **Do not choose or change the conclusions.** The final pairs are exactly the rows of `final_pairs.csv`, in that order. The overall conclusion (which layers work, which do not) is the one in `fact_sheet.md`; do not soften or reverse it.
2. **Every number must come from a file** listed above, preferably `fact_sheet.md` (counts, scores, p-values, thresholds). Never estimate or invent numbers, genes, pathways, trials or citations.
3. Describe as *used* only the databases listed as done in the layer-status table of `fact_sheet.md`. Layers whose status in that table says they were not used (the string reads `NOT used in score`; FAERS and AOP-Wiki are the two) go into Limitations or Negative results, never into Results. No layer is marked 'NOT collected'; resources that were never collected at all are listed at the end of `db_descriptions.md` and belong in Limitations as future work.
4. Use the generated figures and tables unchanged (`report/figures/*.png`; the tables are copied into `skill/sources/`). THERE ARE EIGHT FIGURE FILES - fig1_selection_funnel, fig2_top_pairs, fig3_evidence_breakdown, fig4_pair_paths, fig5_validation_ranks, fig6_pgx_matrix, figS1_data_coverage, figS2_score_distribution - and a finished report contains all eight. Count them before you finish. Every figure that exists must be inserted with the caption from `figure_captions.md`, **cited by number in the paragraph immediately before or after it**, and followed by its take-away in your own words. Write the citation as you place the image, in the same breath - not as a pass at the end, which is how five runs in a row shipped figures that appear in the document and are never named in the text. The reliable shape is to begin the take-away sentence with the number: `Fig. 3 shows ...`, `Fig. 4 traces ...`. Do that for all eight and the check cannot fail; the runs that failed it wrote take-aways that described the picture without ever naming it. The sentence that introduces a figure says `Fig. N` or `(Fig. N)`; the caption alone does not count, because the checker strips captions before it looks. Same for every table: `Table N` in the prose. Do not mention a figure whose file does not exist.
4b. **The three scoring formulas go in a fenced block, each on its own line - never inside a sentence.**
   The builder sets a fenced block in a monospaced face, indented, so `w_A(e)` and `sum_e` line up and
   it reads as an equation. Buried in prose it is set in Times New Roman at body size and comes out as
   garble: a run that wrote "entity weights were w_X(e) = evidence_weight(tier) x IDF(e)" mid-sentence
   produced exactly that complaint from a reader. Write them like this, copying the text from
   `report_spec.md`, and introduce the block with a short sentence before it:

   ```
   w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)
   wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))
   ```

   ```
   score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
   ```

4c. **There are exactly THREE pipe tables**, and these are they: Table 1 records per database,
   Table 2 the final pairs, Table 3 the PGx table. Nothing else in the report is written with `|`.
   The tier/weight table in `methods_definitions.md` is a reference for YOU, not a fourth
   table: one run copied it into Linking method. Write those three weights as a sentence.
   Each of the three carries a caption line of its own that BEGINS `Table 1.`, `Table 2.` or
   `Table 3.` - one run printed all three tables with no caption line anywhere.

   Table 2's caveats are NOT a fourth table. They go under Table 2 as a bold label and bullet
   lines, exactly like this:

   ```
   **Caveats that must be repeated in the text:**

   - **LSD + mianserin** - SHARED CLASS LABEL: ...
   - **cocaine + mazindol** - ROBUSTNESS CAVEAT: ...
   ```

   Two runs got this wrong in opposite directions: one pasted the caveats into the body as prose
   under a `Caveats.` heading (340 words of Results), the other turned them into two extra pipe
   tables. Five tables cost a third run three pages. Bullets under the table are the form.

   **Do NOT print the literature list under Table 2.** It used to go there, and it said each
   pair's evidence a third time: the LEVEL is already a Table 2 column, and the finding and its
   PMIDs belong in that pair's paragraph in 5.3. One run spent 274 words of Results saying the
   ketanserin result twice and the MDMA doses twice. Say each study once, in 5.3.

4d. **A table's numbers are written once, in the table.** The paragraphs in 5.3 may open with a
   short tag - rank, score and the direction verdict - and nothing more. Do NOT reprint the
   shared-target count, the shared-pathway count, the database count or the same/opposite/unknown
   counts: all six are Table 2 columns, the reader has just read them, and one run spent 150 words
   of Results copying that row back out, six times over, in a parenthesis before each paragraph.
   The same rule covers the literature: give the finding and the PMID, not the dose, the arm sizes
   or the trial design, which the reference list and the cited paper already carry. Say in 5.3,
   once, that the numbers stay in Table 2, then leave them there.

   **This rule is about NUMBERS. It is not about NAMES, and it never loosens rule 4.** Every
   one of the eight figures and all three tables must still be called by its number in the
   prose - `Fig. 3 shows ...`, `Table 1 lists ...` - and 4d excuses not one of them. The first
   run to read this rule cited ONE table and NO figure in the whole report: eight pictures
   sitting in the document that the text never mentions, and five of the eleven checks it
   failed were exactly that. Naming a table costs four words and is required; copying its row
   costs twenty-five and is banned. Do both halves.

5. Language: English only. Neutral, concise academic style. Call results *candidates* or *hypotheses*; never "proven", "dangerous combination" or "antidote".
6. No dosage, synthesis, acquisition or use instructions. Include the mandatory disclaimer from `safety_and_sources.md`.
7. Outside sources: only peer-reviewed papers or official institutions (e.g. FDA, OECD, NIH). No blogs or sources without provenance. If a claim has no source in the provided files, omit it.
8. Never edit the draft by hand to fix style. Style problems are fixed in this skill, then the report is regenerated.

# Workflow

```powershell
python skill/scripts/make_figures.py        # writes report/figures/*.png and report/tables/*.md  (Fig. 1, 2, 4, S1, Table 1; Fig. 3 and Table 2 after freezing)
python skill/scripts/make_pair_path_figure.py   # writes report/figures/fig4_pair_paths.png (needs networkx; run after freezing)
python skill/scripts/build_fact_sheet.py    # writes skill/findings/fact_sheet.md and figure_captions.md
# write report/report_draft.md following report_spec.md
python skill/scripts/build_report.py --max-words 4000   # writes report/final_report.docx and warns on length
python experiment/check_report.py <draft>.md # 69 checks: every figure inserted AND cited, Fig. 4 opening 5.3, every
                                             # frozen pair and caveat present, the exact word count and the exact count
                                             # of each capped phrase. MANDATORY, and the LAST thing you do - see
                                             # 'Before you call the report done, RUN THE CHECKER'. Hand over at 0 failed.

## Never name our working files in the report

This bundle points you at its own sections - 'our working notes, section 16', 'fact_sheet.md', 'final_pairs.csv', 'the answer key'. They are addresses INSIDE this instruction set. Your reader has none of them. A real run wrote `...repaired by a separate pharmacological-class layer (fact sheet section 16).` into the finished report, which tells the reader nothing and shows them our scaffolding. Name the thing itself ('the pharmacological class layer'), never where we keep it. The strings `fact sheet`, `fact_sheet.md` and `section 16` must not appear in the report at all.

## Before you call the report done, RUN THE CHECKER

**If you have a copy of the repository, do not count by hand. Run this, and it counts for you:**

```powershell
python experiment/check_report.py <your draft>.md
```

It prints 69 checks with the exact body word count, the exact number of times each capped
phrase appears, the word count of 5.2, 5.3 and 5.4 against their own caps, and every figure
that is inserted but never cited. The three subsection caps are new because a run that was
204, 139 and 300 words over them still scored 66/66 on the old set and landed on exactly
4,000 body words: with one ceiling a writer aims at the ceiling. Fix what it names, run it
again, and hand the report over when it says 0 failed. **This is not optional and it is not
part of reproducing the work - it is the last step of writing the report.** In most runs you
clone the repository to read the skill, so in most runs you can run it.

The three runs before this one failed 11, then 7, then 3 checks. Every one of those failures is
something the script states outright: `body under 4000 words: 4035 words`, `the 'top 100'
definition is not repeated: 3x in the body - report_spec.md allows 2`, `Fig. 2 cited in the
body: inserted but never referred to`. None of them would have survived one run of the script.
A writer who estimates a 4,000-word count is guessing; the script is not.

If you genuinely have no file system - you are reading this as pasted text and there is no
repository - then the manual budget below is what you have. Use it.

## If you cannot run the checker, COUNT

Three real Solar Pro 4 runs of this bundle wrote correct reports of **7,900**, **5,100** and **3,700** words; Results alone was 4,236, then 3,293, against its cap. Telling a writer to count once was not enough, so here are the budgets as a list you can tick off:

**Check each section the moment you finish it, not at the end.** Counting once at the end has
failed in every run: by then the overrun is spread over ten sections and one pass cannot recover it.
Finish a section, count its sentences, cut it there if it is over, and only then start the next one.

**Keep a running total, and stop at the gate.** Write the running word count after each section.
When you finish Results 5.5 the total must be at or under **2,900**; the four sections after it are
worth about 600 words together. Over 2,900 at that gate, you cut Results BEFORE writing Limitations
- not afterwards, when an over-long report is already finished and one revision pass has never
recovered more than a few hundred words. Four runs ended at 3,862, 4,290, 5,018 and 5,370 words
because each one discovered the overrun after the last section was written.

Cut by DELETING whole sentences, not by compressing them. Compression turns ten long sentences into
ten dense ones and saves nothing; the length comes from saying things that need not be said at all.

Sentences are easier to count than words and the cap is the same discipline. These are the real
lengths of the reference report, not aspirations:

| section | sentences | words |
|---|---|---|
| Abstract | 5 | <= 130 |
| Introduction | 2 | <= 110 |
| Data sources | 18 | <= 390 |
| Linking method | 29 | <= 710 |
| 5.1 Overview | 3 | <= 100 |
| 5.2 Final pairs | 10 | <= 430 |
| 5.3 One paragraph per pair | 29 | <= 500 |
| 5.4 Validation | 16 | <= 390 |
| 5.5 Individual differences | 14 | <= 370 |
| Limitations | 23 | <= 590 |
| Conclusion | 4 | <= 130 |
| **body total** | **~153** | **target 3,500, HARD CEILING 4,000** |

**Where it actually goes wrong.** Four real runs came in at 7,900, 5,100, 3,700 and 5,370 words. In
the 5,370 run, Linking method was UNDER the reference length - the overrun was almost entirely two
places:

- **Results, +1,130 words.** 5.4 Validation ran 826 against 390, 5.3 ran 748 against 500, 5.2 ran
  586 against 430, 5.1 ran 227 against 100. Every one of those sections had a table or a figure
  beside it that already carried the numbers being narrated.
- **Data sources, +390 words.** The per-database paragraph turned into a catalogue entry per
  database. One sentence per database is the budget: what was taken and under which filter.

If you are over in 5.4, you are retelling Fig. 5 and the answer-key table. If you are over in 5.3,
you are repeating the caveat and literature blocks that Table 2 already prints. Those are the cuts.

**Results is the one that runs away, and here is why.** The caveat and literature blocks under Table 2 are printed IN THE TABLE, and a table's rows do not count against the limit. One real run repeated those blocks as body prose and spent about 1,200 words on 5.3 alone. Do not do that. State each caveat in ONE sentence of your own and leave the full wording in the table. The reference version of this report fits 5.1 to 5.5 into 1,708 words, split roughly 90 / 415 / 485 / 345 / 380 - if a section of yours is twice one of those numbers, that section is where the overrun is, and duplicated table content is almost always the reason. Nothing in the text stopped it, because the caps sit in a table column that reads like advice. They are not advice. Do this before you hand the report over:

**The cheapest words to lose are the ones a table already carries.** Table rows, figure captions and the reference list do NOT count against the limit; body sentences do. So a number that lives in Table 1, Table 2, Table 3 or a figure belongs THERE, and the body gets one sentence naming the table and saying what it shows. Never walk a reader through a table row by row in prose - that is the single biggest source of overrun in every run so far, and this project is marked on keeping the report short.

0. **Write the report, then revise it ONCE before you hand it over - once, not until it fits.** Three real runs wrote 7,900, 5,100 and 4,900 words in one pass; asked afterwards to cut, the same model reached 3,865 in one revision. One pass does not hit this budget. Plan for two, and stop at two.
   When you revise, DO NOT lose a citation: that revision pass dropped the body's references to Fig. 1, Fig. 6 and Table 2 while shortening the sentences around them. Shorten the sentence, keep the name in it.
1. **Count the body words** (tables, captions and the reference list do not count). The target is 3,500; the HARD CEILING is 4,000. Make ONE cutting pass, from Results first and then Linking method. **If the count is 4,000 or under after that pass, hand the report over. Do not trim again.**
   Nobody may be there to stop you. A real run reached 3,929, then 3,736, and went on shaving the last two hundred words instead of finishing; the person watching had to interrupt it. The binding limit is TWENTY PAGES, and 4,000 words is about fifteen. Two hundred words over target costs nothing. A report that never arrives costs everything.
   Do NOT cut a figure, a table, a caveat, the disclaimer or a frozen number to make room. Do NOT cut the per-database descriptions in Data sources or the score formula and its terms in Linking method: those two are what the work is marked on, and the same run started cutting exactly there. Cut sentences that restate what a table already shows.
2. **Tick off the eight figure files one by one** - fig1_selection_funnel, fig2_top_pairs, fig3_evidence_breakdown, fig4_pair_paths, fig5_validation_ranks, fig6_pgx_matrix, figS1_data_coverage, figS2_score_distribution. figS1 is the one that gets dropped; a real run dropped it. Each one carries its NUMBER in the caption.
3. **Check that every table is referred to in the body**, Table 3 included. A real run printed Table 3 and never mentioned it.
4. **Search the draft and COUNT: `top 100` at most 2x, `computational hypothes` at most 3x** (figure and table captions are excluded from the count), and check `hypothes`, `robust`, `top 12` and `four rules` against the `Say it once` table. Each of those belongs in the one or two
   places the `Say it once` table of `report_spec.md` names. A real run stated "these are computational hypotheses,
   not validated interactions" in the Abstract, the Introduction, a table caption, Limitations AND the Conclusion -
   five times, about 60 wasted words, and it makes the report read like boilerplate rather than like a result. Keep
   the FIRST mention, which is the one that was explaining something, plus the mandatory disclaimer, and cut the rest.
5. **Every cut-off you state needs its reason in the same sentence** - the top 100 and the top 12 both have one in
   `methods_definitions.md` and in our working notes, section 14. A reader who meets a bare "the top 12 pairs" asks
   why 12, and a number with no answer to that reads as a cherry-pick.
6. **No access date, dead URL or re-citation in the body.** The reference list carries all of them. A real run spent
   a Limitations sentence saying which URLs were replaced and when; that belongs in the reference list and the
   working notes, nowhere else.

```

# State of the project (everything named here is FINISHED - nothing is pending)

The old heading said 'Pending parts' while the text said everything was done; two readers reported
it as a contradiction. Nothing in this section is waiting on anything.

The compound list, target/pathway profiles, pair scores, validation and figures 1, 2, 5, 6, S1, S2 are finished. Figures 3 and 4 exist as well (both need the frozen pairs, which are frozen): Fig. 3 goes in Results 5.2 and Fig. 4 in Results 5.3. There are EIGHT figures in total (1, 2, 3, 4, 5, 6, S1, S2) and every one of them must appear in the report. The enzyme + pharmacogenomics layer (ClinPGx) is finished (our working notes, section 9, Fig. 6, Table 3); mind its CIRCULARITY WARNING.
The CTD chemical-gene layer (section 10), the CTD disease-gene analysis (section 11) and the GEO disease layer (section 7) are finished too. Frame section 7 exactly as the fact sheet does: the pair-level overlap test is a NULL result (no compound reaches significance) and must be reported as such, while the individual genes it names may still be listed descriptively, together with the explicit statement that no pair-level association was found and that the pair-level p-values are not evidence. AOP-Wiki was tried twice: the stressor route failed on coverage (section 12) and the gene route (section 13) gave 41/49 coverage and 4 effect-level candidates, all of which were then REJECTED because the direction of effect was opposite to what the AOP requires. Describe both routes and the rejection; AOP-Wiki contributes no pair, and neither route fixes the additive-sedation blind spot. Never list the four AOP-58 pairs as findings.
The pharmacological class layer (our working notes, section 16) is the one repair of the blind spot that worked: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs the score misses (0.37). Whenever the blind spot or Fig. 5 is discussed, give BOTH numbers and the three caveats in section 16 - it is partly circular, it fixes only that one case, and our own pre-specified class list has a flaw we left visible. Never merge it into the pair score and never call it a discovery. The pairs the rule flags beyond the answer key are split into three groups in section 16 and must be written up that way: list ONLY the 6 opioid + phenobarbital pairs of group B, as the concrete face of the blind spot (three of them share no gene at all and score 0.00); give group A one sentence as trivial; present group C as our own false positives, not as candidates. Never print all 38 as one table and never add any of them to the frozen final pairs. The same class data is also attached to the final pairs as a triviality check (`shared_pharm_classes`, `class_caveat`): every non-empty `class_caveat` must appear in the text of 5.3, and cocaine + mazindol must be written up as near-trivial in mechanism (both dopamine uptake inhibitors, direction layer agreeing) as well as the only final pair with no literature.
Direction of effect (our working notes, section 14) annotates the top 12 cross-class pairs only: use it whenever those pairs are discussed, and ALWAYS repeat the MDMA + SSRI correction stated there (high score does not mean potentiation).
The final pairs are now FROZEN (our working notes, section 15, `skill/findings/final_pairs.csv`, Fig. 3, Fig. 4, Table 2). Write Results 5.2 and 5.3 from them, and:
- OPEN 5.3 WITH Fig. 4 (`figures/fig4_pair_paths.png`), before the per-pair paragraphs. It is the map of every route between the two compounds of a pair, and it prints each pair's unknown-direction count under its panel. A report that reaches the per-pair paragraphs without this figure is INCOMPLETE. Because the figure prints those counts, do NOT also write them out pair by pair in the body - there is no word budget for both;
- state the four selection rules (robust, cross-class, evidence, direction known) and the funnel given in section 15;
- state that the direction of effect is UNKNOWN for most shared genes (the grey part of every Fig. 3 bar). Bar length is not evidence of potentiation;
- copy the caveat block printed under Table 2. The `mdma + sertraline` row is flagged SUBSTRATE/RELEASER and must never be presented as a dangerous potentiation - its verdict is attenuation and it agrees with three human studies;
- say which pairs are expected to become STRONGER and which WEAKER. Take the membership from the `direction_verdict` column of `final_pairs.csv` and from the two bullets in fact sheet section 14 - never from memory and never from an older version of this file, because the frozen set changed once when the direction layer was widened. Note that one pair is 'mixed', not weaker, and that the ketanserin evidence supports the 5-HT2A pairs at class level only.
- Check the layer-status table in `fact_sheet.md` before writing. If `final_pairs.csv` is ever missing, write Results 5.1 and 5.4 only, say in 5.2 that the final pairs are pending, and do not invent pairs.
- If a layer is NOT collected, describe it once in Limitations as future work.

# Writing procedure

1. Read the files above. Build a fact sheet in your head: number of compounds, databases, records per database, thresholds, final pairs.
2. Write `report/report_draft.md` section by section using the budgets in `report_spec.md`.
3. Insert figures as `![Caption text](figures/<file>.png)` and tables as a `Table N. ...` line followed by the markdown table (copy from `report/tables/`).
4. Self-check before finishing:
   - Each final pair has: shared targets, shared pathways/key events, mechanism note (if any), source databases, and at least one limitation or counter-evidence sentence.
   - Total body words <= 4,000, target 3,500 (tables and captions excluded). Paragraphs <= 5 sentences.
   - No table repeats information that a figure already shows.
   - The Limitations section states: species mixing, ID-mapping ambiguity, author-chosen thresholds, unverified reference list, that pharmacodynamic pairs were not detected (Fig. 5), the layers not collected, the negative results, and the non-clinical nature.
   - Disclaimer present.
   - All EIGHT figures in `report/figures/` appear once each, in the section named in `report_spec.md`, with their captions, and each is cited in the text. Count the image lines in your draft: fewer than eight means one is missing, and the one most often forgotten is Fig. 4 in Results 5.3.
   - The Methods text mentions: the selection rule (Fig. 1), evidence tiers, potency filter, IDF + hub-excluded run, FDR, and that PubChem includes ChEMBL data.
