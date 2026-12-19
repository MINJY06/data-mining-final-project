# SKILL BUNDLE - VERSION 2026-12-20d

This single file is the COMPLETE instruction set. You are reading it because you have no access
to the project's files: everything you are allowed to use is below, and nothing else exists for you.

Before you write anything, do these three things in your reply:
1. State the version: `SKILL VERSION: 2026-12-20d`.
2. Confirm you can see the line `=== END OF SKILL BUNDLE ===` at the very bottom. If you cannot,
   the paste was cut off - say so and do NOT write the report, because the parts you need are missing.
3. List the 8 figure files named below. A finished report contains all 8.

The figure files that must each appear once in the report, inserted AND cited in the text:
  - figures/fig1_selection_funnel.png
  - figures/fig2_top_pairs.png
  - figures/fig3_evidence_breakdown.png
  - figures/fig4_pair_paths.png
  - figures/fig5_validation_ranks.png
  - figures/fig6_pgx_matrix.png
  - figures/figS1_data_coverage.png
  - figures/figS2_score_distribution.png

You cannot open these image files, and you are not expected to. Insert each one as a markdown image
line - `![Caption](figures/<name>.png)` - using the caption given for it in the figure-captions section
at the end of this bundle. Writing the line IS inserting the figure; do not say a figure is unavailable.

Every file in the list above EXISTS. You are not asked to verify it and you cannot, so inserting
it is not a claim you have checked. The rule elsewhere in these instructions against mentioning a
figure whose file does not exist means: never invent a NINTH figure, and never describe what an
image looks like. It does not mean leave one of these eight out.

---

<!-- ===== BEGIN skill/SKILL.md ===== -->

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

<!-- ===== END skill/SKILL.md ===== -->

---

<!-- ===== BEGIN skill/references/report_spec.md ===== -->

# Report specification

## Document format - the page target means nothing without this

3,500 words is about 14 pages at 11 pt single-spaced and 25 pages at 14 pt double-spaced. The 20-page limit is therefore a
limit on the FORMAT as much as on the writing. `build_report.py` produces exactly this, and anything
written from this skill by hand or by another model should match it:

| element | setting |
|---|---|
| margins | 2 cm, all four sides |
| body text | Times New Roman 11 pt, single spacing |
| figure captions | 9 pt |
| headings | left at the Word theme styles, blue - a deliberate choice, not an oversight |
| table cells | 8 pt, 'Table Grid' borders, header row bold |
| figure width | fit to the text column, never wider |
| page numbers, headers, footers | none |

At these settings the report lands at 10-14 pages with all eight figures and all THREE numbered tables
(Table 1, Table 2, Table 3) in place.
If you cannot control the format (you are a model returning text, not a file), say so once and write the
body to the word budget; do NOT pad or cut the content to hit a page count you cannot measure.

Target: 10-12 pages (limit 20). Body target 3,500 words, hard ceiling 4,000 (tables/captions/references excluded). Shorter is rewarded
when quality is equal, so cut prose before cutting figures.

The 'Must contain' column is written TO YOU. Everything in it is an instruction: what to put in the
section, in what order, and what to leave out. None of it is text to copy. In particular a parenthesis
there is a note to the writer, never part of a heading - a reader of an earlier version of this file
printed a heading reading '5.3 Per-pair routes (Fig. 4 first)', which is this column leaking into the
report. Headings are the section names in the 'Section' column, nothing more.

These budgets are what the work actually takes - they are the reference report's own section lengths, rounded up, not aspirations. Earlier versions of this file published caps the reference report itself missed by 50-90%, and a writer who sees one impossible cap stops believing all of them. They now add up to 3,680 against a 3,500 target: the slack is about 180 words for the whole report, not 180 per section. Above 3,500 keep cutting only until 4,000, the hard ceiling; past one revision pass, hand the report over rather than keep shaving.

| # | Section | Budget | Must contain |
|---|---|---|---|
| 1 | Abstract | <= 130 words | question, data sources (count), method in one sentence, number of final pairs, one-line caveat |
| 2 | Introduction | <= 110 words | why interactions between psychoactive / controlled compounds and neurotoxic or psychiatric adverse effects matter; the question. Do NOT close it by restating the scope or the hypothesis caveat: the Abstract caveat and the mandatory disclaimer already carry both, and a reader who meets the caveat twice in the first half page reads the whole report as boilerplate |
| 3 | Data sources | <= 390 words + Table 1 + Fig. 1 | each database used and its role (compound list: INCB, WHO ATC, PubChem, NCBI Gene; profiles: ChEMBL, PubChem BioAssay; pathways: STRING), what was extracted, record counts (`table1_coverage.md`), the selection rule (Fig. 1, `project_record.md`) |
| 4 | Linking method | <= 620 words | identifier mapping (CID, gene symbols), species handling, the fact that an entity found in several databases is collapsed to ONE entry carrying the highest tier weight it earns and that IDF counts compounds rather than records, so the per-database counts in Table 1 are NOT added together - a reader who meets '1419 PubChem genes' beside '531 ChEMBL genes' and is told nothing assumes the overlap was counted twice, and the code has deduplicated since the first run; evidence tiers and weights, STRING expansion if used, thresholds, score formula (copy from `methods_definitions.md`), the fact that 49 compounds were SELECTED but 48 SCORED and why (our working notes give the compound and the reason; without it a reader computes C(49,2) = 1176, finds 1128 in the report and concludes the scores are wrong), and the REASON behind each cut-off you state - the top 100 and the top 12 both have one in `methods_definitions.md` and in our working notes, section 14, and a cut-off given without its reason reads as a cherry-pick to a marker |
| 5 | Results | <= 1,750 words | 5.1 (<= 100 words) overview bar chart (Fig. 2) and the robust cross-class pairs; 5.2 (<= 460 words) final pairs table (Table 2), the four selection rules (robust, cross-class, evidence, direction known) and the evidence breakdown (Fig. 3), stating that direction is unknown for most shared genes - only if frozen. Two sentences are mandatory here - see 'The two sentences 5.2 must carry' below; 5.3 (<= 440 words) titled exactly 'One paragraph per final pair' - place Fig. 4 at the top of the section, BEFORE the paragraphs (it is the map of every route between the two compounds and shows how few shared genes have a known direction), then one short paragraph per final pair (<= 90 words each): mechanism, the literature finding with its PMIDs, and the caveat. Hard rule 4d governs the opening tag and bans reprinting Table 2's counts or the trial detail behind a citation. Do NOT also write out the per-pair count of unknown-direction genes in the body: Fig. 4 prints it under each panel, and the body has no room for it; 5.4 (<= 350 words) validation against documented interactions (Fig. 5, with its caveats) AND the pharmacological class layer (described in our working notes; name the layer in the report, never the notes) - give both AUROCs on the sedation pairs (main score vs the pre-specified CNS-depressant rule), all three caveats, and PRINT THE SUBSET AND n BESIDE EVERY AUROC - the validation numbers come from several different subsets (all 14 metabolic pairs, the 7 with official sources, the 18 serotonergic/MAOI/QT pairs, the 28 sedation pairs), and a reviewer who met 0.80 and 0.86 with no subset named read them as one quantity stated twice and back-calculated a p-value that fitted neither, and name ONLY the 6 opioid + phenobarbital pairs of group B as examples (group A one sentence, group C as our own false positives); never list all 38 and never add them to the final pairs; 5.5 (<= 370 words) neuro/psychiatric link and individual variability (only if the data exist - see layer status). 5.5 MUST contain a sentence that refers to Table 3 by name. Keep the count of the PRINTED table separate from the count of the full one, e.g. 'Twenty-three compounds have ClinPGx evidence and 21 pass the guideline, label or pharmacogene-family filter; Table 3 lists the 11 with a dosing guideline.' Never attach the full table's count to the printed table. Two real runs printed Table 3 and never mentioned it |
| 6 | Limitations and counter-evidence | <= 590 words | species mixing, ID mapping, absence of experimental validation, DB coverage bias, author-chosen thresholds, unverified reference list, PD pairs not detected (Fig. 5) and the fact that only a human-curated class layer recovers them (section 16, with its circularity), every layer whose status in the fact-sheet layer table contains NOT USED, plus the never-collected resources listed at the end of db_descriptions.md, negative results (FAERS, pathways, CTD), counter-evidence (Cheng 2019), the mandatory disclaimer. ONE SENTENCE EACH, the mandatory disclaimer excepted - it is copied in full. The two rejected layers (FAERS, AOP-Wiki) get one sentence each: the reason for the rejection and the single number that carries it, never the whole rejection history - that is what the working notes are for, and a run that told it in full spent 150 words on layers that produced nothing. NEVER restate an access date, a dead URL or a re-citation in the body: the reference list carries every one of them, and a reader who wants a date looks there. A limitation that a rule already CLOSED says so with its cost in the same sentence ("...which cost no compound: all 49 resolve to one CID"), because a risk stated without its outcome reads as a problem left unsolved |
| 7 | Conclusion | <= 130 words | which pairs, why they are worth follow-up, what would falsify them |
| 8 | References | - | COPY `reference_list.md` AS IT STANDS. Every entry there was checked against the publisher's record; a reference written from memory is the one error this section cannot survive. Do not add an entry that is not in that file, and do not reword one. Retrieval dates are already in it, taken from `provenance_log.csv` |

## Say it once

Each statement below is worth making, and worth making ONCE. A reader who meets the same sentence in
four sections reads it as padding, and this project is marked on keeping the report short. Real runs
spent 100-150 words repeating exactly these.

| Statement | Belongs in | And nowhere else |
|---|---|---|
| the outputs are computational hypotheses, not validated interactions | the Abstract caveat (one line) and the mandatory disclaimer in Limitations | NOT in the Introduction and NOT in the Conclusion. The Table 2 and Fig. 2 captions keep their own short reminder, because a table or a figure is read apart from the body and captions do not count against the word limit |
| the four freeze rules, spelled out | Results 5.2 | the Abstract and Conclusion say "four stated rules" and move on |
| the definition of *robust* (top 100 in both runs), with its reason | Linking method, where the threshold is introduced | Results say "robust" and do not re-define it |
| that direction was annotated for the top 12 pairs only, with its reason | Linking method | Results 5.2 may call it a ranking cut-off in a clause, never a second explanation |
| ChEMBL holds no curated mechanism row for LSD, psilocin, phencyclidine or mianserin | Limitations, under DB coverage bias | not again in the Linking method |

Before you call the report done, SEARCH AND COUNT. Not "look over it" - count the hits, because two
of these are checked mechanically and a run that only glanced at them failed both:

| search the body for | at most | where the last run put the extras |
|---|---|---|
| `top 100` | **2** | the two are: the definition in Linking method, and the count of robust pairs in Results. Runs have put a third in Results 5.2's rule list (write "robust" there, it is already defined) and a fourth in Limitations |
| `computational hypothes` | **3** | 4x: Abstract, Introduction, Limitations, Conclusion - and the row above forbids the Introduction and the Conclusion by name |
| `robust` | - | Results re-defined it after Linking method already had |
| `top 12` | - | - |
| `four rules` | - | - |

Figure and table captions do NOT count: `![Fig. ...](...)` lines and lines beginning `Table N.` are
excluded before counting, so a caption may keep its own reminder.

Where one turns up more often than its row allows, cut the LATER ones. The first mention is the one
that was explaining something; the rest are restating it.

## Figures and tables (generated, do not redraw)

Figures live in `report/figures/` (made by `skill/scripts/make_figures.py`); captions and take-aways are in `skill/findings/figure_captions.md`.

- Fig. 1  `fig1_selection_funnel.png`   flow chart: how 49 compounds were selected by rule (Data sources)
- Fig. 2  `fig2_top_pairs.png`          strongest cross-class candidate pairs with their shared genes (Results 5.1)
- Fig. 3  `fig3_evidence_breakdown.png` shared target genes per FINAL pair, split by direction of effect (Results 5.2; only after final pairs are frozen)
- Fig. 4  `fig4_pair_paths.png`         every connection between the two compounds of each final pair: shared target genes, CYP enzymes and shared pathways, with link shape giving the direction of effect (Results 5.3)
- Fig. 5  `fig5_validation_ranks.png`   answer-key test: where documented pairs rank in our list (Results 5.4 and Limitations)
- Fig. 6  `fig6_pgx_matrix.png`         individual differences: genes with PGx evidence per compound (Results 5.5, bonus item); full list in `report/tables/table_pgx.md`
- Fig. S1 `figS1_data_coverage.png`     records per database. It is generated on every run, so by hard rule 4 it must be inserted, in the Data sources section or an appendix. 'Optional' here means it may go in an appendix, NOT that it may be omitted.
- Fig. S2 `figS2_score_distribution.png` supplement: the score over all 1128 pairs, and split by class combination (being in the same class does NOT raise the score: p = 0.52)
- Table 1 `table1_coverage.md`          database x entity-type counts and number of compounds covered. The file is a bare table: caption it `Table 1. Records extracted per database and entity type.` yourself.
- Table 2 `table2_final_pairs.md`       final pairs with score, evidence counts, direction counts, a direction verdict and the LEVEL of the literature behind each pair - human, class-level, animal tissue or none found (only after freezing). Copy the table AND the caveat block printed under it; the caveat block is mandatory. Do NOT copy a literature list into the report: the level is in the table and the findings belong in 5.3. Its caption is printed at the top of the file.
- Table 3 `table_pgx.md`              the 11 compounds with a dosing guideline (CPIC, DPWG or CERSI) (Results 5.5, bonus item). Caption it `Table 3.`, NOT `Table PGx.` - it is a numbered table like the other two.
  COPY THAT FILE WHOLE and caption it for what it holds: `Table 3. Compounds with a dosing guideline (CPIC, DPWG or CERSI). Drug-label annotations and clinical annotations are in the full 98-row table, `report/tables/table_pgx_full.md`.` Do not promise label annotations in the caption - there are none in these rows. An earlier version printed 33 guideline rows under a caption promising guideline OR label, with a body sentence counting 21 compounds from the full table: three different sets on one page, and a reviewer found it from the PDF alone.

Rules for tables: every table must be referred to by name somewhere in the body ("Table 2 lists ..."), Table 3 included - a table nobody mentions reads as decoration. A table's own rows never count towards the word limit, so put detail THERE and keep the body sentence short.

Rules for figures: insert each figure at the place named above with `![Fig. N. <caption from figure_captions.md>](figures/<file>.png)` - the NUMBER IS PART OF THE CAPTION (`![Fig. 1. Flow chart of ...]`, `![Fig. S1. Records extracted ...]`). A run that left the numbers out produced eight unnumbered images under a body that says 'Fig. 2 shows ...', pointing at nothing;
cite it in the text ("Fig. 2 shows ..."); after each figure add the take-away from `figure_captions.md` in ONE OR TWO SENTENCES OF YOUR OWN. The supplied take-away is written TO YOU and must not be printed: a run that printed it verbatim and then wrote its own paragraph spent 199 words on one figure where 40 would have done. One take-away per figure, yours, short;
do not describe a figure that does not exist (Fig. 3 and Table 2 exist only while the final pairs are frozen; if their files are missing, say in 5.2 that the final pairs are pending instead of describing them).
Captions: use the `**Caption:**` text of `figure_captions.md` VERBATIM, whatever its length - every figure has one, and the `## Fig. N` header line above it is a note to you, not caption text. The two-sentence rule below applies only to a caption you have to write yourself: state what is plotted and the key take-away.


## The two sentences 5.2 must carry

Both belong next to Table 2 - before it, or immediately after it.

**(a) Define the verdict words.** 'Potentiation', 'attenuation' and 'mixed' describe the direction
in which the two compounds push their shared targets, as read off public data; they are not claims
about clinical toxicity. The report used to define this only in Limitations, eleven pages after the
table where a reader first meets 'potentiation (hypothesis)' and decides what it means.

**(b) Give the rank stability of the six.** Read `rank_all` and `rank_nohub` from
`final_pairs.csv`: removing the hub genes moves the six from ranks 1, 5, 7, 10, 13 and 19 to
1, 8, 6, 26, 18 and 7. The order changes; no direction verdict does, and the membership of the six
does not. That sentence is the project's own reproducibility evidence and the report left it out.
It also earns the cocaine + mazindol robustness caveat, because that pair rises to rank 7 while
losing all four of its shared targets.

## Style

- Active voice, present tense for methods ("We map ..."), past tense for what was found.
- One idea per paragraph, <= 5 sentences. Prefer "Table 2 lists ..." over repeating its numbers.
- Use gene symbols in italics only if the symbol is a real HGNC symbol.
- Report uncertainty explicitly ("candidate", "may", "consistent with").

<!-- ===== END skill/references/report_spec.md ===== -->

---

<!-- ===== BEGIN skill/references/methods_definitions.md ===== -->

# Methods definitions (use this wording; thresholds must match the scripts)

## Identifiers
- Compounds are identified by INCB IDS code (when available) and PubChem CID (`data/compounds.csv`).
  Compounds with `cid_status` other than `confirmed` are excluded from scoring and listed as ambiguous/unmatched.
  State the COST of that rule, not just the rule: in the final pool it cost nothing - all 49 scored compounds
  resolve to exactly one CID (`data/compounds_final.csv`, 49 rows, 49 distinct CIDs, none missing). Written
  without the cost it reads to a marker as an unsolved problem that was left in the report.
- Genes/proteins are compared by upper-cased official symbol. Entities from other species are compared by symbol only
  and flagged in `species`; this is an approximation and a stated limitation.

## Evidence tiers and weights (`experiment/common.py`)
| tier | meaning | weight |
|---|---|---|
| 1 | experimental or expert-curated (e.g. ChEMBL/BindingDB assay, ClinPGx, AOP-Wiki) | 1.0 |
| 2 | literature text mining | 0.6 |
| 3 | predicted or neighbour expansion (e.g. STRING neighbour) | 0.3 |

## Differentially expressed genes (disease / neurotoxicity sets)
A gene is retained if |log2 fold change| >= 1 (about a two-fold difference between treated and control)
and FDR <= 0.05 (false discovery rate; the expected share of false positives among the retained genes).
Records without these values (curated associations) are kept as given.
Microarray and RNA-seq datasets are not merged within one context.

## Evidence from PubChem BioAssay (`experiment/10_collect_profiles.py`)
Active outcomes with potency <= 10 uM are tier 1; active without a potency value tier 2; potency above 10 uM is dropped (cytotoxic-burst control).
ChEMBL: human targets with pChEMBL >= 5, tier 1. Pathways: STRING enrichment (KEGG, Reactome, WikiPathways), FDR <= 0.05, >= 2 genes, tier 2.

## Pair score (`experiment/03_score_pairs.py`)
For compounds A and B, per level L in {target (gene/protein), pathway}:

    w_X(e) = evidence_weight(tier) x IDF(e),   IDF(e) = ln(N / df(e)) / ln(N)   (N = scored compounds, df = compounds containing e)
    wJaccard_L(A,B) = sum_e min(w_A(e), w_B(e)) / sum_e max(w_A(e), w_B(e))

Hypergeometric tail probability p = P(overlap >= observed) (equivalent to Fisher's exact test), Benjamini-Hochberg FDR over all pairs.
The gene universe is the union of observed genes, which makes p-values optimistic; ranks are the primary output.

    score = 0.4 x wJaccard_target + 0.3 x wJaccard_pathway + 0.3 x M
    (write multiplication as 'x', never as '*': a markdown renderer eats a bare asterisk as
     emphasis and the operators vanish from the finished document.)

M = mechanism term: 1.0 if one compound inhibits an enzyme that the other is a substrate of, 0.5 if both are substrates of one enzyme, else 0.
Enzyme data: `substrate_of` from ClinPGx (CPIC/DPWG guideline, drug-label annotation or clinical annotation level 1A-2B = tier 1; level 3 of type Metabolism/PK or Dosage = tier 2; level 4 and pseudogenes ignored; genes CYP* and UGT* only);
`inhibits` from tier-1 activity (ChEMBL pChEMBL >= 5 or PubChem potency <= 10 uM) on the five CYP-panel isoforms CYP1A2, 2C9, 2C19, 2D6, 3A4. Built by `experiment/17_collect_clinpgx.py` and `18_build_enzyme_profiles.py`.
Combination rule: score_base = 0.571 x target + 0.429 x pathway (weights 0.4 : 0.3 renormalised over the two layers that exist for every pair). If M > 0: score = 0.7 x score_base + 0.3 x M, otherwise score = score_base.
Reason: enzyme data are incomplete (illicit compounds and pesticides are mostly absent from ClinPGx), so a missing mechanism means "no data" and never lowers a pair. `score_noenzyme` (= score_base) is kept as an independent validation score because the enzyme data and the answer key are both label-based (circular).
Two runs are always made: all genes, and "no-hub" (entities present in >= 25% of compounds removed). A pair is *robust* if it is in the top 100 of both.
Where the 100 comes from, which the report must give once: it is a rank-stability test, not a significance test. The question is whether a pair survives deleting the promiscuous entities, so the cut-off was fixed before any pair was looked at; 100 is about the top 9% of the 1128 pairs and the same order as the 77 pairs passing FDR < 0.05 in the no-hub run, which keeps it from swallowing the significant set or cutting inside it. It is author-chosen, is listed as such in Limitations, and no sensitivity analysis over the cut-off was run. A threshold given with no reason reads as arbitrary even when it is not.
Weights are a modelling choice, not fitted. The score ranks candidates; it does not estimate effect size or direction.
Primary analysis uses human genes only; `--species hmr` adds mouse and rat genes collapsed to human symbols (sensitivity analysis).

## Validation (`experiment/06_validate_known_pairs.py`)
AUROC (Mann-Whitney) of documented interacting pairs vs all other scored pairs, separately for metabolic (PK) and pharmacodynamic (PD) pairs.
Other pairs contain unknown interactions, so AUROC is conservative. The reference list is `data/known_interactions.csv`.
Its sources were graded in three steps: a PubMed search for a paper naming both drugs (`25_verify_known_sources.py`),
a hand review whose verdicts are stored in `data/known_interaction_source_decisions.csv` and applied by
`26_apply_verified_sources.py`, and finally reading the cited documents themselves (`27_read_source_documents.py`,
results per document in `data/known_interaction_documents.csv`). Grades: `verified` = a label or paper naming both drugs,
`class-level` = an official warning or study covering the drug class, `secondary-only` = a secondary document (all
piperonyl butoxide + pyrethroid pairs). No pair is left without a source; the current counts are in the fact sheet, which
also reports AUROC by evidence grade. For the additive-sedation pairs no pair-specific primary study exists, so that part
of the key is class-level by nature. Reading the documents also exposed two defects that the report must state: three QT
pairs cite a methadone label that names neither of their drugs, and two stored URLs were dead.

## Disease linkage (`experiment/04_disease_link.py`)
For each pair and disease context, we count shared target genes that belong to the disease gene set and report a
hypergeometric p-value (background = distinct genes in profiles plus disease genes).

## Direction of effect (`experiment/24_pair_direction.py`)
For each shared target gene of a candidate pair we ask whether each compound ACTIVATES, BLOCKS or is RELEASED BY
(is a substrate of) that gene product. The third category is not cosmetic: MDMA and the amphetamines are carried by
a monoamine transporter and reverse it, so a blocker of that transporter stops them instead of adding to them.
Sources in order: (0) `data/direction_curated.csv`, hand-entered rows that each carry a verbatim quote from a
document in hand (FDA labels, one PubMed abstract); (1) ChEMBL curated mechanism (`action_type`, queried off both
the molecule and its parent); (2) PubChem assay mode (agonist-, antagonist- or releaser-named assay in which the
compound is Active); otherwise `unknown`. Direction is never guessed from the drug class.
How two directions combine is stated in the script, not inferred: activates+activates, blocks+blocks and
releases+releases give `same`; activates+blocks and blocks+releases give `opposite`; activates+releases is left
unresolved, because a releaser and a receptor agonist do not act on the same axis. Annotated only for the top 12
robust cross-class pairs. Coverage is low and that is itself a result: ChEMBL holds no curated mechanism row for
LSD, psilocin, phencyclidine or mianserin, and mianserin is an approved phase-4 drug, so the gap is database
coverage rather than the compounds being illicit.

## Pharmacological class layer (`experiment/28_pharm_classes.py`, `29_class_layer_eval.py`)
MeSH pharmacological classes per compound from PubChem PUG-View. Two pair-level variants:
`class_overlap` = IDF-weighted Jaccard of the two class sets (fails on the blind spot: opioids and
benzodiazepines share no class either); `cns_depressant` = a PRE-SPECIFIED rule that both compounds
carry a class from a fixed CNS-depressant list (Narcotics; Analgesics, Opioid; Hypnotics and Sedatives;
GABA Modulators; Anti-Anxiety Agents; Anesthetics, Intravenous; Adjuvants, Anesthesia; Central Nervous
System Depressants; Barbiturates). The list was fixed before any AUROC was computed; Anticonvulsants and
Antipsychotic Agents were deliberately excluded. A post-hoc sensitivity variant drops "Anti-Anxiety
Agents" and is always labelled post-hoc. NEITHER variant is added to the pair score: both are
label-based and the sedation pairs in the answer key come from a class-level regulatory warning, so the
test is partly circular. Report the layer separately, with that caveat, exactly as the enzyme layer.

Triviality check on the final pairs: selection rule 2 requires the two compounds to come from
different source arms, but an arm records which list a compound came from, not its pharmacology.
`05_freeze_findings.py` therefore attaches `shared_pharm_classes` and `class_caveat` to every final
pair from the class layer. A shared class plus a `potentiation` verdict means the pair is close to
trivial; a shared class with an `attenuation` or `mixed` verdict means the class label is coarse,
not that the mechanism is shared. Repeat any non-empty caveat in the report text.

## Final pair selection (`experiment/05_freeze_findings.py`)
Four rules, applied in this order and printed as a funnel when the script runs:
1. `robust` - top 100 in both the "all" and the "no-hub" ranking.
2. cross-class - the two compounds belong to different arms (same-arm pairs score high trivially).
3. evidence - score >= min-score (0.1) and shared entities from >= 2 databases.
4. direction known - at least one shared target gene whose direction of effect is established for BOTH compounds.
   Without this a pair cannot be called stronger or weaker, which is the question the project asks. Because
   direction was annotated only for the top 12 pairs of rule 1-3, this rule selects from within those 12; it is a
   ranking cut-off, not a hand-picked list.
The top N by score (default 6) are frozen in `skill/findings/final_pairs.csv`, with per-pair counts of same /
opposite / unknown shared genes, a `direction_verdict`, a `direction_caveat` (substrate-releaser rule), and
hand-checked literature notes from `data/pair_literature_notes.csv`. `evidence_table.csv` carries the per-gene
direction, which Fig. 3 stacks by colour.

<!-- ===== END skill/references/methods_definitions.md ===== -->

---

<!-- ===== BEGIN skill/references/db_descriptions.md ===== -->

# Database descriptions

Describe a database only if it appears below under USED. The count for the abstract is fixed in
section 1 of `fact_sheet.md`; do not recount it yourself. One or two sentences each, adapted to what
was actually extracted (retrieval dates in `provenance_log.csv`).

An earlier version of this file was one flat list in which CTD and AOP-Wiki each appeared twice, with a
short generic line and a long specific one, and readers reported it as a contradiction. The three
headings below exist so that each resource appears exactly once, under the status it actually has.

## USED - these produced results in the report

Fourteen bullets, twelve sources. STRING appears twice because the network and the enrichment
endpoint are the same resource used two ways, and MeSH pharmacological classification is reached
through PubChem. The abstract says TWELVE; do not recount from this list.

- **PubChem (NIH/NLM)** - public chemical database; used for compound identifiers (CID) and structure identity checks via PUG REST; also PubChem BioAssay for active compound-gene calls, and MeSH pharmacological classification via PUG-View (see the MeSH entry below).
- **INCB Yellow/Green Lists** - International Narcotics Control Board lists of internationally controlled narcotic drugs (1961 Convention) and psychotropic substances (1971 Convention); used as the starting compound list. Not identical to national legal lists or to all clinical psychiatric drugs.
- **WHO ATC classification** - drug classification; groups N05A (antipsychotics) and N06A (antidepressants) were used to define the psychiatric-drug pool.
- **ChEMBL** - manually curated bioactivity data of small molecules against protein targets (EMBL-EBI).
- **NCBI Gene** - gene records; used to determine the species of each PubChem gene ID.
- **STRING** - protein association network. Edges combine evidence channels (experiments, curated databases, text mining, co-expression, gene fusion, ...); a combined score is thresholded. Physical and functional networks are distinguished.
- **STRING enrichment** (the same resource, a different endpoint) - functional enrichment of a gene set against KEGG, Reactome and WikiPathways; used to turn each compound's gene list into pathways.
- **CTD (Comparative Toxicogenomics Database)** - literature-curated chemical-gene, chemical-disease and gene-disease relations (Davis et al., NAR; cite the current CTD paper and the download date). Used here: curated chemical-gene interactions from the Batch Query, human rows, direct actions only (binding, activity, reaction, response to substance, metabolism, transport), tier 2. Expression-only rows were set aside. The batch query is protected by a bot check; the user downloaded it manually under the non-commercial terms.
- **ClinPGx (formerly PharmGKB)** - pharmacogenomics knowledge: drug-metabolising genes, star-allele variants, population frequencies, drug label annotations. Used for enzyme relations and inter-individual variability.
- **GEO (NCBI)** - public repository of expression datasets, used here to derive differentially expressed genes for neurotoxicity or psychiatric disease contexts.
- **MeSH Pharmacological Classification (NLM, via PubChem PUG-View)** - the pharmacological category a drug belongs to (for example Narcotics, Hypnotics and Sedatives, GABA Modulators, Hallucinogens). Used as a separate layer that links compounds which share no gene but belong to the same pharmacological category; this is the only layer that recovers the additive-sedation blind spot (fact sheet section 16). It is human-curated, partly circular with the answer key, and never merged into the pair score. The labels also contain errors: MDMA is classified there as an antidepressant and an SSRI, which it is not.
- **PubMed / NCBI E-utilities** - bibliographic database of biomedical literature. Used to search for a primary source naming both drugs of each pair in the answer key, and to fetch the full bibliographic record (authors, journal, volume, pages) of every cited paper, so that no citation in this project is written from memory (`experiment/25_verify_known_sources.py`, `26_apply_verified_sources.py`, `data/pair_literature_notes.csv`).
- **FDA drug labels (accessdata.fda.gov) and DailyMed (NLM)** - official prescribing information. Used as the official source behind the documented interactions in the answer key and behind enzyme (CYP) substrate and inhibitor statements, so that a claim rests on a label rather than on memory. Retrieval dates are in `provenance_log.csv`.
- **WHO documents (extranet.who.int)** - World Health Organization technical documents, used here as the official source for one answer-key mechanism: the WHO Prequalification Vector Control Products assessment of piperonyl butoxide (8 June 2021), which states that it is a synergist that inhibits the oxidative and esterase-based metabolism of pyrethroids and so prolongs their insecticidal action. NOTE: the document never uses the words 'cytochrome', 'P450' or 'oxidase' (fact sheet section 6). The P450 reading is OURS, inferred from 'oxidative metabolism'; do not attribute it to WHO. Downloaded with permission.

## QUERIED AND REJECTED - report these as negative results, never as findings

- **openFDA FAERS** - spontaneous adverse-event reports for drugs (FDA). Tested as an extra layer; not used in the score (see `project_record.md`).
- **AOP-Wiki** - Adverse Outcome Pathways: a molecular initiating event (MIE) leads through key events (KE) to an adverse outcome (AO), and two AOPs can share a key event. Queried through the public JSON API. Two routes were tried and BOTH must be described: (a) by stressor (`experiment/21_aop_wiki.py`) - only 11 of 49 compounds registered, no narcotic, rejected on coverage, fact sheet section 12; (b) by gene (`experiment/22_aop_mie_genes.py`, `23_aop_convergence.py`) - MIE proteins mapped to human genes through the Protein Ontology and UniProt, which lifts coverage to 41 of 49 compounds and produced 4 candidate pairs - ALL FOUR OF WHICH WERE THEN REJECTED on direction of effect, so the usable yield from AOP-Wiki is ZERO pairs (fact sheet section 13). Never list those four as findings. Neither route recovers the additive-sedation blind spot. Results are hypotheses; taxonomic applicability must be quoted for any AOP mentioned.

## NOT USED

- **Not used:** BindingDB, LINCS, ClinicalTrials.gov - describe them only if the fact sheet's layer-status table says they were collected.

<!-- ===== END skill/references/db_descriptions.md ===== -->

---

<!-- ===== BEGIN skill/references/safety_and_sources.md ===== -->

# Safety scope and source rules

## Scope
The project analyses public databases and literature. It does not request, and the report must not contain:
purchase, synthesis, handling, administration or self-experimentation instructions for controlled substances;
dosing instructions, recommendations or regimens for anyone to follow; or searches for combinations
intended to increase toxicity. This does NOT ban the dose used in a published human study when it is
quoted as evidence from a cited paper ('ketanserin 40 mg one hour after 100 ug LSD'): that is a
description of what an experiment did, and the literature blocks under Table 2 contain several.
Copy those as they stand. Never turn one into advice, a comparison of strengths, or a suggestion. Interaction candidates are computational
hypotheses. They are not therapeutics, clinically validated antidotes, or guidance for treating poisoning or
choosing medication.

## Wording rules
- Use: "candidate", "hypothesis", "may", "is consistent with", "shares targets with".
- Avoid: "proves", "dangerous mixture", "safe", "antidote", "recommended combination".
- Separate observed facts (database records) from computational predictions (scores, STRING neighbours).
- Direction (stronger vs weaker effect) is stated only from the `direction_verdict` column of `final_pairs.csv` or a mechanism note there, and always as a hypothesis. Where `direction_caveat` or `class_caveat` is filled in, repeat it; where the verdict rests on genes whose direction is unknown, say so.

## Mandatory disclaimer (put in Limitations, verbatim or very close)
"These results are computational hypotheses derived from public databases. They do not establish clinical
effects, are not validated antidotes or therapies, and must not be used for medical decisions or for responding
to poisoning. No combination or dose was searched, ranked or reported for its capacity to increase toxicity: "stronger" here means a larger predicted overlap of molecular targets, nothing more."

The last sentence matters because the project ranks pairs by how STRONGLY they may interact, and a
reader who meets that ranking cold can read it as a search for more toxic combinations. Say what the
ranking is and is not. Do not drop this sentence to save words.

## Allowed sources
Peer-reviewed papers; official institutions (FDA, EMA, OECD, NIH/NLM/NCBI, EMBL-EBI, INCB, WHO); the databases
listed in `db_descriptions.md`. Not allowed: blogs, forums, news, or any claim without a traceable source.
When a blog points to a primary source, cite the primary source only.

## INCB list caveats to mention if relevant
List rows are not unique compounds; INCB lists differ from national legal lists and from all clinically used
psychiatric drugs; unmatched or ambiguous PubChem links were excluded rather than guessed.

<!-- ===== END skill/references/safety_and_sources.md ===== -->

---

<!-- ===== BEGIN skill/references/reference_list.md ===== -->

# Reference list (verified; COPY IT, do not write references from memory)

Every entry below was checked against the publisher's own record (Crossref DOI lookup) or against
NCBI E-utilities on 2026-12-15. Copy this list into the References section as it stands. Do not add
a reference that is not here, and do not reword an entry. This governs the REFERENCES SECTION. The
answer-key CSV cites perhaps ten further papers in its per-pair notes; cite any of those inline as a bare
'PMID 12345678' where the note is used, and do NOT promote them to the reference list - we have not checked
them, and a full record for one would have to be written from memory, which is a citation written from memory is exactly
the error this file exists to prevent.

If you need a source that is not in this list, say in the text that it was not verified rather than
inventing a volume or a year.

## Methods and statistics

1. Rivals I, Personnaz L, Taing L, Potier MC. Enrichment or depletion of a GO category within a
   class of genes: which test? Bioinformatics. 2007;23(4):401-407. doi:10.1093/bioinformatics/btl633
2. Benjamini Y, Hochberg Y. Controlling the false discovery rate: a practical and powerful approach
   to multiple testing. J R Stat Soc Series B Stat Methodol. 1995;57(1):289-300.
   doi:10.1111/j.2517-6161.1995.tb02031.x
3. Judson RS, Houck KA, Martin MT, Richard AM, Knudsen TB, et al. Editor's Highlight: Analysis of
   the effects of cell stress and cytotoxicity on in vitro assay activity across a diverse chemical
   and assay space. Toxicol Sci. 2016;152(2):323-339. doi:10.1093/toxsci/kfw092
4. Cheng F, Kovacs IA, Barabasi AL. Network-based prediction of drug combinations. Nat Commun.
   2019;10:1197. doi:10.1038/s41467-019-09186-x
5. Sparck Jones K. A statistical interpretation of term specificity and its application in
   retrieval. J Doc. 1972;28(1):11-21. doi:10.1108/eb026526

Notes from the check, which you may use but need not print:

- Entry 2's title was shortened to "Controlling the false discovery rate" in an earlier draft. That
  is not the paper's title; the full title is above.
- Entry 3 has an erratum (Toxicol Sci. 2016;153(2):409, doi:10.1093/toxsci/kfw148). The article
  cited above is the original; the erratum changes nothing we rely on.
- Entry 5 was reprinted in J Doc. 2004;60(5):493-502 (doi:10.1108/00220410410560573). Cite the 1972
  original, as above.

## Database papers

6. Davis AP, Wiegers TC, Sciaky D, et al. Comparative Toxicogenomics Database: update 2027. Nucleic
   Acids Res. Published online 2026 Oct 23. doi:10.1093/nar/gkag1041. PMID 42922360.
   (CTD's terms of use ask that the current database paper be cited. This is the version current at
   the download date; it was still advance access, so it has no volume or page numbers yet.)

## Database citations with retrieval dates

Dates come from `provenance_log.csv`; do not change them.

The log is append-only, so a script that was run twice appears twice. Rows marked SUPERSEDED in
their note column are earlier runs; the LAST row for a file is the one the results use. (The
first `profiles.csv` run shows 2604 rows and the second 1950; 1950 is the figure in the fact
sheet and in Table 1.)

- PubChem (NIH/NLM), PUG REST and PUG-View, accessed 2026-12-13 and 2026-12-14.
- ChEMBL (EMBL-EBI), accessed 2026-12-14.
- STRING (EMBL-EBI), enrichment against KEGG, Reactome and WikiPathways, accessed 2026-12-14.
- NCBI Gene, accessed 2026-12-14.
- ClinPGx (formerly PharmGKB), API api.clinpgx.org/v1, accessed 2026-12-14.
- CTD (Comparative Toxicogenomics Database), Batch Query, downloaded manually by the user under the
  non-commercial terms, accessed 2026-12-14. Cite reference 6 with it.
- GEO (NCBI), GSE174409, GSE87194, GSE101521, accessed 2026-12-14. All three accessions were confirmed live in GEO on
  2026-12-15. The SERIES hold 80, 38 and 86 samples; the case/control numbers ANALYSED here are 40,
  38 and 59 (fact sheet section 7). Those are different counts of different things - do not mix them.
- PubMed / NCBI E-utilities, accessed 2026-12-14.
- FDA drug labels and DailyMed (NLM), accessed 2026-12-14 and 2026-12-15.
- INCB Yellow and Green Lists of internationally controlled substances.
- WHO ATC classification, groups N05A and N06A.
- WHO Prequalification, Vector Control Products assessment of piperonyl butoxide, 8 June 2021,
  accessed 2026-12-14.
- AOP-Wiki, public JSON API, queried 2026-12-14. Not used in any result; it appears only among the
  negative results.

## Labels read in full for the answer key (DailyMed SPL, accessed 2026-12-15)

These four were read because all six QT pairs had previously cited the methadone label alone.

- CELEXA (citalopram) tablet, Allergan.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177
- HALOPERIDOL DECANOATE injection, Hikma Pharmaceuticals USA.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=914026da-103a-4466-abd5-3763e9d55b67
- CHLORPROMAZINE HYDROCHLORIDE tablet, Amneal Pharmaceuticals NY.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aa086a21-de85-4b03-af58-49b70acf8cf0
- METHADONE HYDROCHLORIDE tablet, Camber Pharmaceuticals.
  https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8f4cf84e-165c-489d-a668-0f715053f196

What they say, and the one claim they do NOT support, is recorded in
`known_interaction_documents.csv`; the short version is in fact sheet section 7.

## Literature cited in the pair notes

Every record below was fetched from PubMed on 2026-12-15 (esummary + abstract), not recalled.
Copy the citation, not just the PMID.

7.  Choi DW, Peters S, Viseskul V. Dextrorphan and levorphanol selectively block N-methyl-D-aspartate
    receptor-mediated neurotoxicity on cortical neurons. J Pharmacol Exp Ther. 1987;242(2):713-720.
    PMID 3039122. (levorphanol blocks NMDA-mediated neurotoxicity; mouse cortical neurons, in vitro)
8.  Preller KH, Burt JB, Ji JL, et al. Changes in global and thalamic brain connectivity in LSD-induced
    altered states of consciousness are attributable to the 5-HT2A receptor. eLife. 2018;7:e35082.
    doi:10.7554/eLife.35082. PMID 30355445. (ketanserin given BEFORE 100 ug LSD fully blocked the
    subjective and neural effects)
9.  Becker AM, Klaiber A, Holze F, et al. Ketanserin reverses the acute response to LSD in a randomized,
    double-blind, placebo-controlled, crossover study in healthy participants. Int J Neuropsychopharmacol.
    2023;26(2):97-106. doi:10.1093/ijnp/pyac075. PMID 36342343. (ketanserin 40 mg 1 h AFTER 100 ug LSD cut
    the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics)
10. Holze F, Vizeli P, Ley L, et al. Acute dose-dependent effects of lysergic acid diethylamide in a
    double-blind placebo-controlled study in healthy subjects. Neuropsychopharmacology. 2021;46(3):537-544.
    doi:10.1038/s41386-020-00883-6. PMID 33059356. (LSD dose-response; cited ONLY for 'LSD activates
    HTR2A' in direction_curated.csv - it is NOT a ketanserin study)
11. Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by
    the serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-521. PMID 10731626.
12. Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and
    vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-274. PMID 11106307.
    (CITALOPRAM, not paroxetine - an earlier draft of this list mislabelled it)
13. Farre M, Abanades S, Roset PN, et al. Pharmacological interaction between MDMA (ecstasy) and paroxetine:
    pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-962.
    doi:10.1124/jpet.107.129056. PMID 17890444. (this is the paroxetine study)
14. Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in
    humans. Psychopharmacology (Berl). 2007;189(4):565-573. doi:10.1007/s00213-006-0576-z. PMID 17047932.
    (print the year as 2007, the issue year; the epub was 2006 Oct 18)

Two errors were found and fixed on 2026-12-15, both of them descriptions rather than numbers:

- PMID 33059356 was described as 'ketanserin before LSD'. It is Holze 2021, an LSD dose-response study
  with no ketanserin arm. The ketanserin-pretreatment evidence is reference 8 (PMID 30355445), and the
  doses previously printed for it (40 mg ketanserin, 200 ug LSD) were in neither paper.
- PMID 11106307 was described as 'paroxetine before MDMA'. It is a CITALOPRAM study. The answer-key CSV
  had it right all along; only the reference list was wrong.
## What is still not verified

Say this in Limitations rather than hiding it:

- Full texts of the PubMed-only references were read at abstract level only.
- The six QT pairs rest on drug labels, not on a study of the pair. Two are drug-specific
  (the CELEXA label names methadone and chlorpromazine); four are class-level.
- No US chlorpromazine label states a QT risk at all. Four labelers were searched on 2026-12-15.

<!-- ===== END skill/references/reference_list.md ===== -->

---

<!-- ===== BEGIN skill/references/project_record.md ===== -->

# Project record: what was done, why, and what did not work

Use this file for the *reasoning* behind the pipeline (Linking method, Limitations, Conclusion). Numbers are NOT here:
take them from `skill/findings/fact_sheet.md`. Dead ends are listed on purpose; the report states the important ones.

## Question
Which compounds (controlled narcotics, psychotropics, psychiatric drugs, pesticides) may interact - strengthening or weakening
each other's effects - judged from public databases? "Interaction" is operationalised as **overlap of target genes and
pathways**, plus metabolic (enzyme) evidence where available. The output is a ranked list of computational hypotheses.

## Pipeline (script -> output)
| step | script | what it does |
|---|---|---|
| 1 | `experiment/00*.py` | Build compound pools: INCB Yellow/Green lists matched to PubChem CIDs; WHO ATC N05A/N06A psychiatric drugs; course pesticide list. Count available data per compound. |
| 2 | `00h_species_filter.py` | Look up the species of every PubChem gene ID in NCBI Gene (human / mouse / rat kept; rodent genes collapsed to the human symbol). |
| 3 | `00f`, `00i` | Select the final 49 compounds with an explicit rule (see below). |
| 4 | `10_collect_profiles.py` | Target genes per compound: ChEMBL human targets (pChEMBL >= 5, tier 1); PubChem BioAssay actives (potency <= 10 uM tier 1, active without potency tier 2, weaker dropped). |
| 5 | `11_collect_pathways.py` | STRING enrichment of each compound's human gene set against KEGG, Reactome, WikiPathways (FDR <= 0.05, >= 2 genes). |
| 6 | `03_score_pairs.py` | Weighted-Jaccard overlap per level, IDF down-weighting of common entities, hypergeometric p, Benjamini-Hochberg FDR, run with and without hub genes. |
| 7 | `06_validate_known_pairs.py` | AUROC against `data/known_interactions.csv`. |
| 8 | `12`, `13` | Adverse-event layer test (openFDA FAERS) - negative result. |
| 9 | `05_freeze_findings.py` | freeze the final pairs into `skill/findings/` (done; see item 6 and fact sheet section 15). |

## Selection rule for compounds (why these 49)
- Pool: INCB rows with a PubChem CID; mixtures removed; footnote digits stripped from names.
- Eligible: max(ChEMBL human targets, PubChem genes) >= 10 and min >= 5. A single database with many genes and nothing else was rejected because it
  admitted data-poor compounds; requiring both >= 10 was rejected because it dropped clinically central drugs (e.g. methadone, cocaine, phenobarbital).
- Diversity: cluster by structure (Morgan r=2, 2048 bits, Tanimoto, average linkage, cut 0.7); keep at most 2 per group, ranked by data availability.
  Grouping by target-set similarity was tried and rejected (degenerate: 23 of 31 compounds fell in one cluster).
- Psychiatric arm: WHO ATC N05A/N06A, cut 0.8, one per group, top 12. Pesticide arm: PubChem genes >= 10 (ChEMBL has almost no pesticide data - documented exception).
- Reason for the rule: the professor supplied no psychiatric-drug list we could use, and hand-picking drugs is not defensible; an availability + diversity rule is reproducible.
- Honest caveat: every threshold is the authors' choice.

## Design decisions and the reason for each
- **Evidence tiers** (1 experimental, 2 derived, 3 predicted; weights 1.0/0.6/0.3): lets weak evidence count less instead of being discarded.
- **Potency filter on PubChem actives**: high-throughput "active" calls without potency are often cytotoxicity artefacts (Judson et al. 2016); dropping > 10 uM calls removed generic hub genes (generic genes present in >= 20 of the 48 compounds fell from 11 to 1; this is a descriptive count, NOT the hub definition used in the pipeline, which is presence in >= 25% of compounds - see methods_definitions).
- **IDF weighting + a hub-excluded run**: genes shared by many compounds (e.g. HTR2A, CYP2D6) say little about a specific pair. IDF is borrowed from information retrieval (Sparck Jones 1972); its use for chemical-gene overlap is our adaptation and has no peer-reviewed validation, so the hub-excluded run is always reported next to it.
- **Hypergeometric test = Fisher's exact test** (Rivals et al. 2007) for overlap significance; BH correction over all pairs. The gene universe is the union of observed genes, so p-values are generous; ranks are more trustworthy than p-values.
- **Species**: human is the primary analysis; mouse/rat genes are used only to decide eligibility (rodent-only data would otherwise exclude compounds such as PMA).
- **PubChem vs ChEMBL**: PubChem BioAssay includes ChEMBL data, so agreement is not independent confirmation; no bonus is given for it.

## Results in one paragraph (details: fact sheet)
Shared target and pathway overlap ranks documented metabolic (CYP) interactions far above other pairs, but is at chance level for documented pharmacodynamic
pairs (additive sedation, serotonin syndrome, QT). Bright same-class blocks dominate the heatmap and are expected; a small set of cross-class pairs stays highly
ranked with and without hub genes and is the source of the final candidates.

## What did not work (state in Limitations / Negative results)
1. CTD batch query is behind a bot check, which was NOT bypassed. The user downloaded the files manually instead, so CTD IS used: it contributes tier-2 chemical-gene rows (fact sheet section 10) and the gene-disease analysis of section 11. What failed was automated access, not the layer.
2. Target-set clustering for diversity: degenerate -> replaced by structure clustering.
3. STRING pathway layer: shared pathways are generic CNS terms; no gain for pharmacodynamic pairs.
4. openFDA FAERS adverse-event layer: only 22/49 compounds covered; similarity at chance for PD pairs; strongly correlated with co-reporting. Not used. (openFDA without an API key caps a count query at 500 terms; no key was created.)
5. All planned layers are collected (ClinPGx enzyme/PGx, CTD chemical-gene, CTD disease sets, GEO disease sets). AOP-Wiki was queried twice - by stressor (rejected on coverage, section 12) and by MIE gene (41/49 compounds, 4 candidate pairs, all later rejected on direction of effect, section 13). Report both; neither enters the pair score. See the layer-status table in the fact sheet.
6. The final pairs are frozen (section 15). They were chosen by four stated rules - robust, cross-class, evidence from >= 2 databases, and direction of effect known for at least one shared gene - not by inspection. The fourth rule exists because the question asks whether a combination becomes stronger or weaker, which a count of shared genes alone cannot answer. Direction was annotated for the top 12 pairs only (section 14), so the fourth rule selects from within those 12; the direction of most shared genes remains unknown, and Fig. 3 shows that share in grey rather than hiding it.

7. DECIDED AND FINAL - do not revisit: the pair `cocaine + mazindol` stays in the final six, with its caveats stated, even though the class layer shows both compounds are Dopamine Uptake Inhibitors and the direction layer agrees they act the same way, which makes it near-trivial in mechanism terms, and even though it is the only final pair with no literature at all. The reason it passed selection is a real flaw: rule 2 compares source ARMS (which list a compound came from: INCB narcotics, WHO psychotropics, psychiatric drugs, pesticides), and an arm is an administrative label, not pharmacology. The rule was deliberately NOT rewritten, because changing a selection criterion after seeing which pairs it produces is exactly the practice this project avoids everywhere else. Report the weakness; do not engineer it away. Anyone regenerating this report must keep the pair and keep ALL THREE of its weaknesses: `class_caveat` (same mechanism class), `robustness_caveat` (every shared target gene is a hub, so the no-hub run finds zero overlap and its place in the robust set rests on a pathway Jaccard of 1.0 that is itself vacuous), and the absence of any literature. The robustness weakness was found later, by the reproducibility test on `skill/`, and it strengthens rather than changes this decision.

## Corrections made during the project (keep out of the results, may appear in the Methods as caveats)
- "Genes confirmed by both ChEMBL and PubChem deserve a bonus" was retracted (not independent).
- The first 18 narcotic/psychotropic compounds were picked from memory and then replaced by the rule above.

## Literature available for citation

The list used to live here, with the warning 'check exact bibliographic details before submission'
and a note that Benjamini & Hochberg 1995 was 'not re-checked'. Both are obsolete, and a reader
holding this file and `reference_list.md` at the same time saw them contradict each other.

**Every citation now lives in `skill/references/reference_list.md`, already checked** against the
publisher's record (Crossref) or NCBI E-utilities on 2026-12-15, with DOIs. Copy that file into the
References section. What was found while checking, for the record:

- Benjamini & Hochberg 1995 HAS been re-checked. Its title was shortened here to 'Controlling the
  false discovery rate'; the paper's title continues ': a practical and powerful approach to
  multiple testing'. Fixed in `reference_list.md`.
- Judson 2016 has an erratum at a different volume and page; the original is what we cite.
- Spärck Jones 1972 was reprinted in 2004 at a different volume and page; the 1972 original is what
  we cite.
- The CTD database paper was added, because CTD's terms of use ask for it.

Why each is cited: Rivals 2007 (hypergeometric = Fisher's exact test); Benjamini & Hochberg 1995
(BH FDR); Judson 2016 (cytotoxic burst); Cheng, Kovács & Barabási 2019 (shared targets do NOT
predict therapeutic combinations - this is the counter-evidence citation, not a supporting one);
Spärck Jones 1972 (IDF).

Database retrieval dates are in `reference_list.md`, taken from `provenance_log.csv`.
Do not cite anything that is not in this list or in a provided file.

<!-- ===== END skill/references/project_record.md ===== -->

---

<!-- ===== BEGIN skill/findings/fact_sheet.md ===== -->

# Fact sheet (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)

Every number below comes from a file in data/ or experiment/results/. Quote only these numbers.

## 1. Layer status

**Compounds selected vs scored** (say BOTH in the report, with the reason). Selected into the final pool: **49**. Actually scored: **48**, giving C(48,2) = **1128** pairs. The difference is cyphenothrin (F043): it entered the pool on its mouse/rat gene count, has no human target gene, and the primary analysis is human-only. So N in the IDF formula is 48, not 49. A report that writes "1128 pairs from 49 compounds" with no explanation invites the reader to compute C(49,2) = 1176 and conclude the scores are wrong.

**Database count for the abstract** (report_spec section 1 asks for a count, so it is fixed here rather than left to the writer). Distinct public sources actually USED - INCB, WHO ATC, PubChem (compound records, BioAssay and MeSH pharmacological classification), NCBI Gene, ChEMBL, STRING, ClinPGx, CTD, GEO, PubMed, FDA/DailyMed labels, WHO documents: **12**. Queried but NOT used in any result: openFDA FAERS and AOP-Wiki - 2, both reported as negative results. Use 12 in the abstract and name the two rejected ones in Limitations.

| Layer | Status | Note |
|---|---|---|
| Compound list (INCB, WHO ATC, pesticides) | done | 49 compounds |
| Target genes (ChEMBL, PubChem BioAssay) | done | 1950 rows |
| Pathways (STRING enrichment: KEGG, Reactome, WikiPathways) | done | 2503 rows |
| Adverse events (openFDA FAERS) | tested, NOT used in score | chance-level and confounded, see Section 'Negative results' |
| Enzyme / metabolism + individual differences (ClinPGx API, CYP-panel assays) | done | 92 enzyme rows for 31 compounds; 495 ClinPGx PGx records for 23 compounds; 260 pairs have a documented enzyme mechanism |
| Pharmacological classes (PubChem / MeSH) | done, reported SEPARATELY (never in the score) | 43/49 compounds, 123 class rows; pre-specified CNS-depressant rule reaches AUROC 0.98 on the sedation pairs that the score misses (section 16). Partly circular: report with that caveat |
| AOP-Wiki key events | collected twice, NOT used in score | stressor route rejected on coverage (section 12); MIE-gene route gave 41/49 compounds but its 4 candidates were rejected on direction of effect (sections 13, 14). Report as a negative result, not as a missing layer |
| Disease gene sets (GEO: GSE174409 OUD, GSE87194 schizophrenia, GSE101521 depression) | done | 471 rows; no neurotoxicity-exposure set |
| CTD (curated chemical-gene interactions, direct actions only) | done | 732 rows for 44 compounds; downloaded manually under CTD non-commercial terms; the bot check was never bypassed. PUT THIS PROVENANCE IN THE CTD CITATION LINE, NOT IN THE BODY: a sentence about what entered the score should say what the rows are, not who fetched them |
| Final pairs frozen (skill/findings/final_pairs.csv) | done |  |

A layer marked NOT collected / NOT used must be named in Limitations and must not be described as part of the results.

## 2. Compounds

- Final list: 49 compounds = 21 psychotropic, 12 psychiatric, 9 pesticide, 7 narcotic (`data/compounds_final.csv`).
- Scored with human genes: 48 compounds, 1128 pairs. No human gene after the potency filter (excluded from scoring): cyphenothrin.
- Names by arm:
  - narcotic: cocaine, codeine, dextropropoxyphene, fentanyl, levorphanol, methadone, pethidine
  - psychotropic: 2c-b, GHB, LSD (lysergide), MDA (tenamfetamine), alprazolam, amineptine, amphetamine, carisoprodol, diazepam, dmt, mazindol, mdma, mescaline, nordazepam, oxazepam, pentobarbital, phencyclidine, phenobarbital, pma, psilocin, zolpidem
  - psychiatric: aripiprazole, chlorpromazine, citalopram, clozapine, fluoxetine, fluvoxamine, haloperidol, mianserin, paroxetine, phenelzine, sertraline, sulpiride
  - pesticide: bifenthrin, cypermethrin, cyphenothrin, deltamethrin, etofenprox, permethrin, phenothrin, piperonyl butoxide, prallethrin

## 3. Selection funnel (Fig. 1)

- INCB rows with a PubChem CID: 320 unique CIDs; mixtures removed (cannabis, opium, poppy, coca leaf): 1; single compounds 319.
- Enough data (one database >= 10 genes and the other >= 5): 44; structure groups: 19; kept (max 2 per group): 28.
- Psychiatric (WHO ATC N05A/N06A): 134 resolved to a CID; enough data 103; structure groups 21; kept 1 per group, top 12 = 12.
- Pesticides (course list): 13 with a CID; PubChem genes >= 10: 9.
- Structure grouping: Morgan fingerprint radius 2, 2048 bits, Tanimoto distance, average linkage; cut 0.7 (INCB) and 0.8 (psychiatric).
- All thresholds (10, 5, 0.7, 0.8, cap 2) are the authors' choices, not taken from the literature.

## 4. Extracted records (Table 1, Fig. S1)

COPY THE TABLE BELOW INTO THE REPORT AS Table 1, EVERY ROW. It must name every database whose
rows enter the pair score, not only the target-gene ones: a Table 1 with three rows understates
the database diversity. Counts come straight from the profile files.

| Database | entity type | rows | compounds |
|---|---|---|---|
| STRING enrichment (KEGG, Reactome, WikiPathways) | pathway | 2503 | 42 |
| PubChem BioAssay | gene | 1419 | 48 |
| CTD | gene | 732 | 44 |
| ChEMBL | gene | 531 | 39 |
| PubChem BioAssay | enzyme | 38 | 18 |
| ClinPGx | enzyme | 31 | 17 |
| ChEMBL | enzyme | 23 | 9 |
| **total** | | **5277** | |

- Target-gene rows: 1950 (ChEMBL 531; PubChem BioAssay 1419). Pathway rows: 2503.
- Median distinct genes per compound by arm: narcotic 7, pesticide 20, psychiatric 44, psychotropic 18.
- Evidence tiers (rows): ChEMBL: tier 1=531; PubChem BioAssay: tier 1=1326, tier 2=93.
- PubChem rule: active with potency <= 10 uM = tier 1; active without potency = tier 2; potency > 10 uM dropped.
- Hub genes removed in the 'no-hub' run (present in >= 25% of compounds): 25 (ABCB1, ADRA1A, ADRA2A, ADRA2B, ADRA2C, AR, CYP2B6, CYP2C19, CYP2C9, CYP2D6, CYP3A4, DRD1, DRD3, HTR1A, HTR2A ...).
- PubChem BioAssay contains ChEMBL records, so agreement of the two sources is NOT independent confirmation.

## 5. Pair scores (Fig. 2)

- score = 0.4 x target weighted-Jaccard + 0.3 x pathway weighted-Jaccard + 0.3 x mechanism; weights renormalised over layers that have data (target 0.571, pathway 0.429, mechanism 0) for the MAJORITY of pairs, which have no documented enzyme relation. Where one exists the score becomes 0.7 x score_base + 0.3 x mechanism - see section 9 and its CIRCULARITY WARNING; `score_noenzyme` is the enzyme-free, independent score. Entity weights = evidence weight x IDF.
- Pairs with target-overlap FDR < 0.05: 325 (all genes), 77 (hub genes removed). Robust (top 100 in both runs): 82.
- The hypergeometric background is the union of observed genes (~400, pharmacologically biased), so p-values are optimistic; rely on ranks and the no-hub run.

Top 10 pairs by score:

| pair | score | shared targets | shared pathways | robust |
|---|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 | True |
| 2c-b + dmt | 0.577 | 12 | 30 | True |
| alprazolam + zolpidem | 0.564 | 9 | 14 | True |
| 2c-b + mescaline | 0.539 | 8 | 27 | False |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 | True |
| dmt + mescaline | 0.516 | 8 | 25 | False |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 | True |
| 2c-b + psilocin | 0.486 | 14 | 33 | True |
| clozapine + fluoxetine | 0.481 | 45 | 87 | True |
| psilocin + mianserin | 0.477 | 14 | 34 | True |

Robust pairs between different arms (red boxes in Fig. 2), 40 total, strongest first:

| pair | score | shared targets | shared pathways |
|---|---|---|---|
| levorphanol + phencyclidine | 0.686 | 8 | 49 |
| LSD (lysergide) + mianserin | 0.526 | 16 | 36 |
| LSD (lysergide) + aripiprazole | 0.499 | 23 | 39 |
| psilocin + mianserin | 0.477 | 14 | 34 |
| mdma + sertraline | 0.470 | 18 | 35 |
| mdma + mianserin | 0.462 | 14 | 29 |
| cocaine + mazindol | 0.450 | 4 | 9 |
| psilocin + aripiprazole | 0.428 | 17 | 36 |
| psilocin + sertraline | 0.423 | 11 | 35 |
| LSD (lysergide) + citalopram | 0.413 | 7 | 24 |

## 6. Validation against documented interactions (Fig. 5)

- Reference list `data/known_interactions.csv`: 60 pairs (46 pharmacodynamic, 14 metabolic). Sources were searched but only partly verified (see status counts below); the report must cite the URLs in the CSV and say which pairs are class-level only.
- Metric: AUROC of documented pairs vs all other pairs (other pairs include unknown interactions, so AUROC is conservative). 0.5 = chance.

| score | PK AUROC (p) | PD AUROC (p) |
|---|---|---|
| target_wjaccard | 0.86 (1e-06) | 0.58 (0.038) |
| pathway_wjaccard | 0.85 (2e-06) | 0.49 (0.55) |
| score_noenzyme | 0.86 (1e-06) | 0.55 (0.15) |
| mechanism_score | 0.64 (0.006) | 0.57 (0.012) |
| score | 0.83 (1e-05) | 0.56 (0.086) |
| score_nohub | 0.84 (4e-06) | 0.53 (0.28) |

- n: PK 14, PD 46 (as scored pairs).

Median percentile of the combined score per mechanism group (1.0 = best of all pairs):

| mechanism | n | median percentile |
|---|---|---|
| CYP2D6 inhibition changes exposure to substrate | 6 | 0.96 |
| serotonergic interaction (MDMA + SSRI) | 4 | 0.96 |
| serotonin syndrome (SSRI + MAOI) | 5 | 0.91 |
| CYP1A2 inhibition raises clozapine exposure | 1 | 0.90 |
| additive QT prolongation (hERG) | 6 | 0.86 |
| CYP inhibition raises pyrethroid exposure (synergist) | 7 | 0.73 |
| serotonin syndrome / hypertensive crisis with MAOI | 3 | 0.59 |
| additive CNS/respiratory depression (opioid + benzodiazepine) | 24 | 0.43 |
| additive CNS depression (barbiturate + benzodiazepine) | 4 | 0.24 |

Source check of the reference list (`verification_status`, searched 2026-12-14; details, URLs and PubMed IDs per pair in the CSV): verified (drug-specific label or paper) 15, class-level (official warning or study covers the drug class, not the named pair) 38, secondary-only 7, not found 0.

A PubMed source search over all 60 pairs (experiment/25, 26) looked for a paper naming BOTH drugs. 12 pairs now carry a PubMed ID with a full bibliographic record fetched from PubMed rather than typed from memory; the remaining pairs rest on the class-level documents already cited. Statuses changed for five pairs: MDMA + paroxetine not-found -> verified (a controlled human study of exactly that pair); MDMA + sertraline, MDMA + phenelzine and paroxetine + haloperidol not-found -> class-level; and paroxetine + aripiprazole class-level -> verified (the aripiprazole label names paroxetine). **The honest result of that search is itself a limitation: for the additive-sedation pairs no pair-specific primary study was found, so that part of the answer key is class-level by nature, and the PD AUROC is measured against regulatory class labels rather than against pair-specific evidence.** The AUROC values did not change, because the pairs did not change - only their evidence grades did.

The source DOCUMENTS were then opened one by one (`data/known_interaction_documents.csv`), not just their URLs. State all of this in Limitations:

- The FDA 2016 opioid + benzodiazepine action was read and CONFIRMED: on 31 August 2016 the FDA required class-wide boxed warnings and Medication Guides for prescription opioid analgesics, opioid-containing cough products and benzodiazepines (nearly 400 products), naming extreme sleepiness, respiratory depression, coma and death. It names example drugs, never individual pairs.
- Two URLs stored in the answer key are DEAD: the 2016 Drug Safety Communication itself (HTTP 404; the FDA marks it ARCHIVED) and the FDA CYP2D6 page (HTTP 404). Live replacements are in the document table. Cite the live URLs with the access date 2026-12-14.
- Scope caveat: the FDA action applies to US-marketed products, but dextropropoxyphene was withdrawn in the US and nordazepam is not US-marketed, so two of our compounds sit outside the document cited for their pairs.
- The WHO piperonyl-butoxide document (8 June 2021) says PBO inhibits the oxidative and esterase-based metabolism of pyrethroids, prolonging their INSECTICIDAL action. It never writes 'cytochrome P450' (the words cytochrome, P450 and oxidase do not occur in it), and the rest is a human EXPOSURE assessment for treated nets, not a human interaction study. Our mechanism wording 'CYP inhibition' is therefore an interpretation, and these 7 pairs stay secondary-only.
- The phenelzine (NARDIL) and meperidine (DEMEROL) labels both name the other drug, so pethidine + phenelzine is drug-specific, not class-level. The aripiprazole (ABILIFY) label names fluoxetine AND paroxetine as the CYP2D6 inhibitors requiring a dose cut, which upgraded paroxetine + aripiprazole to verified.
- The phenobarbital label supports additive CNS depression but never writes 'benzodiazepine' (it says alcohol or other CNS depressants), so those 4 pairs stay class-level.
- **A mis-citation in our own answer key, found by reading the document, and since repaired:** all six QT pairs cited the methadone label; it names neither drug in three of them (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram). On 2026-12-15 each of the six was re-cited from the label most relevant to it, read in full. That did NOT give all six a label naming both drugs, and the grades say which is which: the CELEXA (citalopram) label names BOTH methadone and chlorpromazine in its list of QTc-prolonging drugs to avoid and states that concomitant use 'can cause additional QT prolongation compared to the use of CELEXA alone', so methadone + citalopram and chlorpromazine + citalopram moved class-level -> verified; the haloperidol label warns against concomitant QTc-prolonging drugs without naming any of them, so the three haloperidol pairs stay class-level. A further finding: FOUR US chlorpromazine labels (Amneal, Chartwell, Henry Schein, Aurobindo) were searched and contain NO QT, torsades or ECG statement at all, so chlorpromazine's QT attribution rests on the CELEXA label naming it, not on its own labelling. Grades moved verified 13 -> 15, class-level 40 -> 38; no AUROC in the report changed (the PD 'verified only' subset went n=9 -> 11, AUROC 0.81 either way).
- **An error of ours that a document corrected:** MDMA + fluoxetine was briefly downgraded to class-level because the PubMed search missed the relevant paper. The study cited in the answer key turned out to be a controlled human study of exactly that pair (Tancer and Johanson 2007, PMID 17047932: fluoxetine attenuated most positive subjective effects of MDMA). It was restored to verified, and it adds a third SSRI to the human evidence that SSRIs BLUNT MDMA - the evidence against our own direction label for MDMA pairs (section 14).

Combined-score AUROC by evidence quality of the reference pairs (n = pairs; top10% = pairs ranked in the top 10% of all pairs; chance = 10%):

| reference subset | PK AUROC (p), n, top10% | PD AUROC (p), n, top10% |
|---|---|---|
| all listed pairs | 0.83 (1.1e-05), n=14, 4 | 0.56 (0.086), n=46, 9 |
| verified + class-level (drop 'secondary-only' and 'not-found') | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |
| verified only (drug-specific primary source) | 0.95 (0.00084), n=4, 3 | 0.81 (0.00017), n=11, 5 |
| all except the 7 piperonyl-butoxide pairs | 0.92 (5.1e-05), n=7, 4 | 0.56 (0.086), n=46, 9 |

Split of the PD pairs: sedation pairs (opioid/barbiturate + benzodiazepine, 28 pairs) AUROC 0.37; serotonergic, MAOI and QT pairs (18 pairs) AUROC 0.86 (p 1.1e-07), top10% 9. The SAME split on `score_noenzyme`, which is what the Fig. 5 take-away quotes because that is the independent score: sedation 0.41, serotonergic/MAOI/QT 0.76; and PK on verified+class-level pairs without the piperonyl-butoxide rows 0.80. So the PD failure is concentrated in additive-sedation pairs (the two drugs act on different targets: opioid receptors vs GABA-A); pairs that share serotonin or monoamine targets are ranked well. All these pairs are class-level or verified, but the split was chosen after seeing the data (exploratory).

Note: the 7 piperonyl-butoxide pairs HOLD THE PK RESULT DOWN, they do not prop it up - dropping them raises PK AUROC from 0.83 to 0.92. They also have the weakest sources. But without them PK has only 7 pairs and the estimate is unstable. State this in the report.

Interpretation: shared-gene evidence (and the enzyme layer) separates metabolic (CYP) pairs, but not pharmacodynamic pairs. Do not claim the score predicts interactions in general.

## 7. Disease gene sets and overlap with drug targets

Three GEO bulk RNA-seq case-control series (human postmortem brain, downloaded with the user's permission; files listed in `data/provenance_log.csv`). Each was analysed separately with PyDESeq2 (covariates in `experiment/15_geo_deg.py`); a gene is a disease gene if |log2FC| >= 1 and FDR <= 0.05. Microarray and RNA-seq were not merged.

| context | series | cases / controls | genes tested | FDR <= 0.05 | + |log2FC| >= 1 | FDR <= 0.1 |
|---|---|---|---|---|---|---|
| opioid use disorder, NAC | GSE174409 | 20 / 20 | 22048 | 2210 | 272 | 3216 |
| opioid use disorder, DLPFC | GSE174409 | 20 / 20 | 21548 | 1592 | 170 | 2498 |
| schizophrenia, DLPFC | GSE87194 | 19 / 19 | 27779 | 0 | 0 | 26 |
| major depressive disorder, BA9 (DLPFC) | GSE101521 | 30 / 29 | 21305 | 31 | 29 | 33 |

Consistency check: the GSE101521 GEO summary reports 35 genes at adjusted P < 0.1 for depression; this re-analysis finds 33 at FDR <= 0.1 (similar order of magnitude, not identical pipeline).
- The schizophrenia set (GSE87194) has NO gene passing FDR <= 0.05; do not describe schizophrenia-related overlap.
- No dataset is a toxicant- or drug-exposure experiment: opioid use disorder samples reflect drug exposure, comorbidity and medication together.

Overlap of drug targets with disease genes. Universe = compound-profile human genes that were also tested in the dataset:

| context | universe genes | disease genes inside universe |
|---|---|---|
| OUD_NAC_GSE174409 | 448 | 12 |
| OUD_DLPFC_GSE174409 | 445 | 10 |
| SCZ_DLPFC_GSE87194 | 463 | 0 |
| MDD_BA9_GSE101521 | 450 | 9 |

- Pair level (hypergeometric, 3584 pair x context tests): 55 tests with p < 0.05 (about 179 expected by chance, no correction). Pair tests are not independent (the same one or two genes recur), so these p-values must not be presented as evidence.
- Compound level (BH within context): 0 of 192 compound x context tests have q < 0.05. Smallest raw p-values:

| compound | context | targets tested | disease genes hit | p | q | genes |
|---|---|---|---|---|---|---|
| aripiprazole | OUD_NAC_GSE174409 | 68 | 6 | 0.004 | 0.21 | ADRA2A;C1R;HTR1A;IL6;THBS1;TNFRSF10C |
| mescaline | OUD_NAC_GSE174409 | 8 | 2 | 0.017 | 0.40 | ADRA2A;HTR1A |
| fluoxetine | OUD_NAC_GSE174409 | 58 | 4 | 0.056 | 0.70 | ADRA2A;BDNF;CDKN1A;HTR1A |
| 2c-b | OUD_NAC_GSE174409 | 16 | 2 | 0.064 | 0.70 | ADRA2A;HTR1A |
| MDA (tenamfetamine) | OUD_NAC_GSE174409 | 18 | 2 | 0.079 | 0.70 | ADRA2A;HTR1A |
| dmt | OUD_NAC_GSE174409 | 19 | 2 | 0.087 | 0.70 | ADRA2A;HTR1A |

Interpretation: the disease layer is descriptive. Individual genes (ADRA2A, HTR1A in opioid use disorder nucleus accumbens; CCL2, SELE, CXCL8, THBD, PLAUR in depression or OUD DLPFC) can be named as shared target-disease links, but no compound or pair shows enrichment that survives multiple-testing correction. The report must not claim a neuropsychiatric link for the final pairs beyond naming these genes.

## 8. Negative results (state them in the report)

- Adverse-event layer (openFDA FAERS): only 22 of 49 compounds have a FAERS name (illicit substances and pesticides do not). AE-term similarity AUROC: PD 0.53, PK 0.56 (231 pairs). Correlation of AE similarity with co-reporting (drugs listed in the same report): Spearman 0.69. Not used in the score.
- Pathway layer: shared pathways are generic CNS terms (neuroactive ligand-receptor interaction, serotonergic synapse, ADHD/autism...) and did not improve pharmacodynamic pairs.
- CTD's automated access is protected by a bot check and was not bypassed; the user downloaded the data manually instead. Target-set Jaccard clustering of compounds was degenerate and was replaced by structure clustering.
- Cheng, Kovacs, Barabasi 2019 (Nat Commun 10:1197) report that shared targets do not predict therapeutic drug combinations: our score is a hypothesis-prioritisation tool, not a validated predictor.

## 9. Enzyme layer and individual differences (ClinPGx)

- 34 of 49 compounds resolve to a ClinPGx chemical (illicit substances and pesticides mostly do not); 23 have at least one PGx record (495 records: clinical annotations, CPIC/DPWG guidelines, drug-label annotations). ClinPGx evidence levels: 1A-1B high, 2A-2B moderate, 3 low, 4 preliminary (level 4 is ignored).
- Enzyme rows in the score: `substrate_of` from ClinPGx (guideline/label or level 1A-2B = tier 1; level 3 with Metabolism/PK or Dosage = tier 2) and `inhibits` from tier-1 activity on the 5 CYP-panel isoforms (CYP1A2, 2C9, 2C19, 2D6, 3A4). 92 rows, 31 compounds.
- The 92 enzyme rows are NOT all ClinPGx. Split by source: ChEMBL 23 rows / 9 compounds, ClinPGx 31 rows / 17 compounds, PubChem BioAssay 38 rows / 18 compounds. Do not write that the enzyme layer came from ClinPGx alone.
- Mechanism score: 1.0 if one compound inhibits an enzyme that metabolises the other, 0.5 if both are substrates of the same enzyme. 250 pairs score 1.0 and 10 score 0.5 (of 1128).
- Score rule: score = score_base (target + pathway, renormalised) unless a mechanism exists, then 0.7 x score_base + 0.3 x mechanism. A missing mechanism never lowers a pair (no data is not no interaction). `score_noenzyme` is the old score without this layer.
- CIRCULARITY WARNING: enzyme data come from drug-label-based sources (ClinPGx, labels) and the reference list of documented interactions is also label-based, so the PK validation of `score` is NOT independent. Quote `score_noenzyme` as the independent test and `score` as the knowledge-assisted one (see Section 6).
- Limitations: ClinPGx lists a gene when variation changes exposure; it does not list every substrate. 'inhibits' is inferred from assay activity (binding could be non-inhibitory). Pesticide substrates are unknown (they are metabolised by CYPs and esterases not covered by ClinPGx), so piperonyl butoxide + pyrethroid has mechanism 0 even though it is a documented synergist.

Top pairs with a documented enzyme mechanism (strongest first):

| pair | score | score without enzyme layer | note |
|---|---|---|---|
| alprazolam + zolpidem | 0.564 | 0.377 | zolpidem inhibits CYP3A4, which metabolises alprazolam (hypothesis: higher exposure to alprazolam) |
| LSD (lysergide) + mianserin | 0.526 | 0.323 | LSD (lysergide) inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| LSD (lysergide) + aripiprazole | 0.499 | 0.284 | LSD (lysergide) inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole) |
| clozapine + fluoxetine | 0.481 | 0.259 | fluoxetine inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises fluoxetine (hypothesis: higher exposure to fluoxetine); clozapine and fluoxetine are both substrates of CYP2D6 (possible competition) |
| psilocin + mianserin | 0.477 | 0.253 | psilocin inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| aripiprazole + mianserin | 0.477 | 0.252 | mianserin inhibits CYP2D6, which metabolises aripiprazole (hypothesis: higher exposure to aripiprazole); aripiprazole inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin); aripiprazole and mianserin are both substrates of CYP2D6 (possible competition) |
| clozapine + haloperidol | 0.473 | 0.248 | haloperidol inhibits CYP2D6, which metabolises clozapine (hypothesis: higher exposure to clozapine); clozapine inhibits CYP2D6, which metabolises haloperidol (hypothesis: higher exposure to haloperidol); clozapine and haloperidol are both substrates of CYP2D6 (possible competition) |
| mdma + sertraline | 0.470 | 0.242 | mdma and sertraline are both substrates of CYP2B6 (possible competition); sertraline inhibits CYP2C19, which metabolises mdma (hypothesis: higher exposure to mdma); mdma and sertraline are both substrates of CYP2C19 (possible competition); mdma inhibits CYP2D6, which metabolises sertraline (hypothesis: higher exposure to sertraline) |
| mdma + mianserin | 0.462 | 0.231 | mdma inhibits CYP2D6, which metabolises mianserin (hypothesis: higher exposure to mianserin) |
| fluvoxamine + phenelzine | 0.453 | 0.219 | phenelzine inhibits CYP2C19, which metabolises fluvoxamine (hypothesis: higher exposure to fluvoxamine); phenelzine inhibits CYP2D6, which metabolises fluvoxamine (hypothesis: higher exposure to fluvoxamine) |

Individual differences (pharmacogenomics): compounds with a CPIC/DPWG guideline and the genes involved:

| compound | guideline genes |
|---|---|
| aripiprazole | CYP2D6 |
| citalopram | CYP2C19, CYP2D6, HTR2A, SLC6A4 |
| clozapine | ACKR1, CYP1A2, CYP2D6 |
| codeine | COMT, CYP2D6, OPRM1 |
| fentanyl | COMT, OPRM1 |
| fluoxetine | CYP2D6, HTR2A, SLC6A4 |
| fluvoxamine | CYP2C19, CYP2D6, HTR2A, SLC6A4 |
| haloperidol | CYP2D6 |
| methadone | COMT, CYP2B6, CYP2D6, OPRM1 |
| paroxetine | CYP2D6, HTR2A, SLC6A4 |
| sertraline | CYP2B6, CYP2C19, CYP2D6, HTR2A, SLC6A4 |

Full table with the strongest evidence per compound-gene pair: `report/tables/table_pgx.md` (98 rows).
The table lists 21 compounds, not 23: a row is kept only if its strongest evidence is a guideline or a drug label, or the gene is in a pharmacogene family (CYP, UGT, ABC, SLC, HLA, DPYD, COMT, HTR, DRD, OPRM). chlorpromazine and pethidine have ClinPGx records but nothing that passes that filter, so the two counts are both right - say which one you mean.
Interpretation for the report: a CYP2D6 or CYP2C19 inhibitor can make a normal metaboliser behave like a poor metaboliser (phenoconversion), so the same pair can be more or less hazardous depending on the person's genotype and co-medication. This is a hypothesis about individual differences; no doses or clinical advice.

## 10. CTD layer (Comparative Toxicogenomics Database)

- Source: CTD Batch Query 'chemical-gene interactions, curated', exact terms, downloaded by the user from ctdbase.org (non-commercial terms; cite CTD). Human rows only; 732 compound-gene rows for 44 compounds went into the score (tier 2).
- Only direct interactions (binding, activity, reaction, response to substance, metabolic processing, transport/uptake, synthesis, hydrolysis...) are scored. 3545 human rows that only describe changes in expression, secretion, phosphorylation, methylation or co-treatment were set aside (`data/ctd_expression_only.csv`), to keep the CTD genes closer to 'direct chemical-gene relations' and stop a few large transcriptome studies from supplying most genes of some compounds (e.g. phenobarbital 1,225 human genes before filtering, 29 after). No paper was found that tests this exact filter; CTD itself separates expression from binding/activity actions, but this is the authors' choice. Sensitivity (run 2026-12-14, data/ctd_filter_sensitivity.csv): adding the expression-only rows back as tier 3 changes the ranking very little (Spearman 0.988, top-50 overlap 45/50) and does not change validation (PK AUROC 0.86 vs 0.85), but it raises the number of pairs with target FDR < 0.05 from 325 to 580. So the filter is a precaution, not a decisive step; do not claim it was needed to avoid hub artefacts. CTD genes are 'chemical-related genes', not necessarily binding targets.
- CTD genes per compound after filtering: median 9, max 68. Not in CTD or no human interaction: 2C-B, amineptine, cyphenothrin (not found), levorphanol and mescaline (no human gene).
- Sensitivity (with vs without CTD genes): Spearman rank correlation of the pair score 0.969; top-50 pairs shared 45/50; robust pairs kept 76, new 6, lost 4 (i.e. 76+4=80 robust WITHOUT CTD, 76+6=82 WITH it - the 82 of section 5; the three numbers are not meant to sum). The ranking is stable, so CTD adds coverage and evidence for existing pairs more than it creates new ones.
- Limitation: CTD curation depends on how much each chemical has been studied, so well-studied compounds (cocaine, clozapine, deltamethrin) get more genes than rarely studied ones.

## 11. Overlap with curated disease gene sets (CTD gene-disease)

Five CTD disease pages (direct evidence only): Opioid-Related Disorders, Substance-Related Disorders, Major Depressive Disorder, Schizophrenia, Neurotoxicity Syndromes. Disease gene = direct evidence (marker/mechanism or therapeutic) only; inferred rows ignored. Analysis fixed BEFORE looking at results (`experiment/20_ctd_disease_overlap.py`): compound target genes from ChEMBL+PubChem (independent of CTD), universe = all human target genes of the 49 compounds, hypergeometric test, BH over compounds x diseases. The `nonpesticide_universe` variant was added AFTER seeing the main result (exploratory) to test the confound that psychoactive drugs target brain genes and pesticides do not.

| disease | direct disease genes | of which in the universe |
|---|---|---|
| Opioid-Related Disorders | 21 | 4 of 299 |
| Substance-Related Disorders | 413 | 55 of 299 |
| Major Depressive Disorder | 25 | 4 of 299 |
| Schizophrenia | 174 | 26 of 299 |
| Neurotoxicity Syndromes | 134 | 17 of 299 |

Main result: 11 of 230 compound-disease tests have BH q < 0.05 (about 12 p < 0.05 would be expected by chance; 54 observed). None of the pesticides is significant. With the non-pesticide universe: 14 significant.

| disease | compound | target genes | in disease set (expected) | q | disease genes among its targets |
|---|---|---|---|---|---|
| Substance-Related Disorders | fluoxetine | 44 | 19 (8.1) | 0.005 | ACHE, CCKBR, CHRM5, CNR1, CYP2D6, DRD1, DRD2, FOS, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR6, OPRK1, SIGMAR1, SLC6A3, SLC6A4, SMAD3 |
| Substance-Related Disorders | mianserin | 38 | 17 (7.0) | 0.005 | CHRM2, CHRM5, CNR1, CYP2D6, DRD1, DRD2, DRD3, DRD4, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR3A, HTR6, OPRK1, SLC6A4 |
| Substance-Related Disorders | methadone | 7 | 6 (1.3) | 0.014 | ABCB1, CYP2B6, DRD3, OPRD1, OPRK1, OPRM1 |
| Major Depressive Disorder | paroxetine | 40 | 4 (0.5) | 0.016 | CACNA1C, HTR2A, MPO, SLC6A4 |
| Schizophrenia | mianserin | 38 | 10 (3.3) | 0.019 | CNR1, DRD1, DRD2, DRD3, DRD4, HRH1, HTR2A, HTR6, HTR7, SLC6A4 |
| Schizophrenia | LSD (lysergide) | 28 | 8 (2.4) | 0.041 | DRD1, DRD2, DRD3, DRD4, HRH1, HTR2A, HTR6, HTR7 |
| Substance-Related Disorders | LSD (lysergide) | 28 | 12 (5.2) | 0.046 | CYP2D6, DRD1, DRD2, DRD3, DRD4, ESR1, HRH1, HTR1A, HTR1B, HTR2A, HTR2C, HTR6 |
| Substance-Related Disorders | paroxetine | 40 | 15 (7.4) | 0.048 | CHRM2, CHRM5, CNR1, CYP2D6, HRH2, HTR2A, HTR6, MPO, OPRD1, OPRK1, OPRM1, SIGMAR1, SLC6A3, SLC6A4, TACR1 |
| Substance-Related Disorders | clozapine | 66 | 21 (12.1) | 0.049 | CHRM2, CHRM5, CYP2D6, DRD1, DRD2, DRD3, DRD4, HRH1, HRH2, HTR1A, HTR1B, HTR2A, HTR2C, HTR3A, HTR6, NR3C1, OPRD1, OPRK1, SIGMAR1, SLC6A4, SMAD3 |
| Substance-Related Disorders | citalopram | 22 | 10 (4.0) | 0.049 | CHRM2, COMT, DRD1, DRD3, HRH1, HRH2, HTR2A, HTR2C, SIGMAR1, SLC6A4 |
| Substance-Related Disorders | haloperidol | 76 | 23 (14.0) | 0.049 | ABCB1, BCHE, CHRM2, CHRM5, CXCL8, CYP2D6, DRD1, DRD2, DRD3, DRD4, ESR1, HRH1, HRH2, HTR1A, HTR2A, HTR2C, HTR6, NR3C1, OPRM1, SIGMAR1, SLC6A3, SLC6A4, TACR1 |

Pair level (shared target genes of a pair inside a disease set): 545 of 3420 pair-disease tests have p < 0.05 (about 171 expected), 77 have q < 0.05. Use it only to annotate final pairs with disease context.
Interpretation: the enrichment is carried by well-known aminergic and opioid genes (dopamine, serotonin, histamine, muscarinic and opioid receptors, SLC6A4), i.e. antidepressants, antipsychotics, psychedelics and methadone hit genes that the literature already links to substance use, depression and schizophrenia. This behaves like a positive control for the target profiles, not like evidence for a drug-drug interaction. Do not call it a discovery.
Biases to state: curated sets favour well-studied genes and well-studied drugs have well-studied targets; the same literature feeds CTD and ChEMBL/PubChem; CTD chemical genes were NOT used here because adding them is circular (cocaine: 41 of 56 genes in the Substance-Related set).
Contrast with the GEO expression layer (Section 7): none of the drug target sets overlaps significantly with genes that change in postmortem brain, so the curated link is about known disease genes, not about expression changes.

## 12. AOP-Wiki (attempted, not usable: coverage)

Motivation: the score cannot see 'pharmacodynamic overlap' interactions, where two compounds hit different receptors but converge on one organism-level outcome (opioid + benzodiazepine -> respiratory depression). An Adverse Outcome Pathway encodes exactly that missing link (molecular initiating event -> key events -> adverse outcome), so two compounds whose AOPs share a key event would show effect-level convergence without gene overlap. Checked with `experiment/21_aop_wiki.py` via the public AOP-Wiki JSON API (aopwiki.org, read 2026-12-14; 884 stressors, 598 AOPs indexed).

- Coverage: 11 of 49 compounds are registered as AOP-Wiki stressors (narcotic 0/7, pesticide 5/9, psychiatric 5/12, psychotropic 1/21). No narcotic is covered at all.
- Those compounds give 14 compound-AOP links over 11 distinct AOPs. Pairs in which BOTH compounds have an AOP: 55 of 1128 (4.9%). Of the 60 documented interacting pairs, 6 have both compounds covered (4 of them are piperonyl butoxide + pyrethroid, i.e. the weakest-sourced group).
- The only key events shared by more than one of our compounds belong to the SSRI AOPs (fluoxetine, fluvoxamine, sertraline), and they are shared through the molecular initiating event 'inhibition of the serotonin transporter (5-HTT/SERT)' - a shared *target*, which the gene-overlap score already finds. Those AOPs are ecotoxicological (mussel valve movement, spawning, population growth rate), not human neurology, so they add no human effect-level link.
- Decisive check: AOP-Wiki does contain the events 'Respiratory distress/arrest' (AOP 16 acetylcholinesterase inhibition; AOP 94 sodium channel inhibition) and 'N/A, sedation' (AOP 99 histamine H2 antagonism), but none of these AOPs runs through opioid or GABA-A receptors and none lists our compounds as stressors. The pathway needed to connect an opioid and a benzodiazepine at the effect level is simply not in the database.
- Conclusion for the report: AOP-Wiki was tried (it is the recommended resource for this kind of question) and is reported as a negative result. The blind spot measured in Section 6 (additive-sedation pairs, AUROC below chance) could not be repaired with it. Outputs kept: `data/aop_compound_coverage.csv`, `data/aop_stressor_matches.csv`, `data/aop_compound_aops.csv`, `data/aop_compound_events.csv`.

## 13. AOP-Wiki, second attempt: entering through the gene (experiment/22, 23)

Section 12 entered AOP-Wiki through its stressor lists and failed on coverage. This second attempt enters through the GENE instead, which does not require our compounds to be registered: a compound 'enters' a molecular initiating event (MIE) when one of its human target genes is the protein of that MIE; the AOP's key-event relationships are then walked downstream to get the compound's effect set. A pair whose compounds share NO target gene but whose effect sets intersect is exactly the class the pair score is blind to. Criteria fixed before results were seen.

- This recovers coverage: 41 of 49 compounds enter at least one AOP (vs 11 of 49 by the stressor route), with all four compound classes represented, over 94 AOPs.
- Gene mapping (`22_aop_mie_genes.py`): of 1,966 AOP-Wiki events, 1,169 are molecular or cellular; only 184 of them carry a Protein Ontology object that resolves to a human gene (148 distinct genes). 607 events have no event components at all and 357 have components but no protein object (e.g. event 1353 'Binding to voltage-gated sodium channel' carries only a GO process), and 30 protein terms had no human descendant in the Protein Ontology. These are ROW counts in `data/aop_mie_unmapped.csv` (994 rows over 990 events: an event with two protein terms gets a row per term, and a few events map through one term while another fails). Do not add them up and expect 1,169 - count events, not rows. Mapping used PR -> human descendant (PR:<UniProt accession>, label '... (human)') -> UniProt gene symbol; protein names were never guessed.

- Result: 431 pairs share a downstream event, but 425 of them enter through the SAME MIE, i.e. they share a target and the pair score already finds them. Only 6 pairs enter at genuinely different points, and 4 share no target gene at all - the blind-spot class. All 4 of those sit on AOPs whose taxonomic applicability names human. They did not survive verification (see below), so the final count of usable effect-level candidate pairs from AOP-Wiki is ZERO.

| pair | entry (compound -> MIE gene) | AOP | shared outcome | species |
|---|---|---|---|---|
| oxazepam + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| oxazepam + piperonyl butoxide | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| oxazepam + prallethrin | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |
| clozapine + etofenprox | see `data/aop_compound_entry.csv` | 58 | KE Accumulation, Fatty acid; KE Increased, Triglyceride formation; KE Activation, SREBF1 ... | human, mouse, rat; human, mouse, rat ... |

**All four candidates were checked against the source assays and the literature on 2026-12-14 and all four FAILED on the direction of effect. Do not present them as findings.** AOP 58 is 'NR1I3 (CAR) SUPPRESSION leading to hepatic steatosis', so entry requires a compound that switches CAR off. In PubChem the three pesticides are the opposite: etofenprox, piperonyl butoxide and prallethrin are Active in CAR AGONIST assays (TOX21_CAR_LUC_Agonist; prallethrin's 4.27 uM value comes from ATG_PBREM_CIS, the phenobarbital-responsive-enhancer readout of CAR ACTIVATION) and Inactive or Inconclusive in every CAR antagonist assay. Published work agrees: piperonyl butoxide needs CAR to produce liver hypertrophy in mice and raises Cyp2b10, i.e. it activates CAR. Oxazepam likewise enters through the PPAR arm only as a PPARG ANTAGONIST (Active in AID 743191/743199, Inactive in every PPARG agonist assay), while the AOP's PPAR arm requires more PPAR signalling, not less; its ~5.6 uM antagonist-mode activity is also the classic cytotoxicity artefact (Judson 2016), the very thing the 10 uM filter was meant to catch.
Why this happened, and why it belongs in the report: our profiles record only that a compound is 'active' at a gene, never whether it switches that gene's product ON or OFF, while an AOP's initiating event is defined by direction. This is the same agonist/antagonist problem already stated as a reason the effect layer is hard (morphine and naloxone both map to OPRM1). It is a limitation of the method, demonstrated here on a concrete case rather than asserted. Fixing it would need a direction-annotated activity source (e.g. ToxCast assay mode per call), which is future work.
Clozapine keeps a literature-supported link to hepatic steatosis (a rodent study reports SREBP-, PPAR- and LXR-controlled genes up and hepatic triglyceride accumulation within 48 h, which matches this AOP's downstream key events), but its PPARG record here is tier 2 (one assay, no potency) and its entry direction is unverified, so it is not a candidate pair either.
Equally important for the report: this route did NOT recover the sedation blind spot. No pair converges on respiratory depression or sedation. AOP-Wiki's 'Respiratory distress/arrest' sits only on acetylcholinesterase and sodium-channel pathways and its 'sedation' event only on a zebrafish histamine-H2 pathway, so the opioid + benzodiazepine gap stays open.
Caveats to state: entry genes are dominated by promiscuous targets (SLC6A4 20 compounds, ADRA1A, HTR2C, KCNH2), which is why 425 of 431 pairs are trivial; only 23 of the 71 AOPs behind any candidate name human in their taxonomic applicability, the rest being fish, molluscs or insects (`data/aop_candidate_species.csv`); and a shared downstream event means 'two routes to the same outcome', not a demonstrated interaction. A variant adding CTD chemical-gene rows is in `data/aop_convergence_pairs_withctd.csv` and is reported separately, never merged.

## 14. Direction of effect for the top candidate pairs (experiment/24_pair_direction.py)

Section 13 showed that `profiles.csv` records only that a compound is active at a gene, never whether it switches that gene's product on or off, and that this killed the AOP layer. Rebuilding every profile with direction was out of scope, so direction was looked up only for the shared genes of the top 12 cross-class robust pairs. Sources, strongest first: (0) hand-curated rows in `data/direction_curated.csv`, each carrying a verbatim quote from a document we hold - FDA labels and one PubMed abstract - added because the curated ChEMBL table covers only a drug's approved indications while an FDA label often states the receptor mechanism outright; (1) ChEMBL `mechanism` (curated action_type; the row hangs off either the molecule or its parent, so both are queried); (2) PubChem assay mode (whether the Active calls came from agonist-, antagonist- or releaser-named assays). Unresolved is reported as unknown; nothing was inferred from drug class.

**The layer has three categories, not two: activates / blocks / releases.** The third one exists because MDMA and the amphetamines are carried BY a monoamine transporter and reverse it, so a blocker of that transporter STOPS them instead of adding to them - a fact three human SSRI + MDMA studies demonstrate, and one that a binary label cannot express. How two directions combine is stated explicitly in the script rather than inferred: activates+activates, blocks+blocks and releases+releases are SAME; activates+blocks and blocks+releases are OPPOSITE; activates+releases is left unresolved because a releaser and a receptor agonist do not act on the same axis.

- Coverage: 147 (pair, shared gene) lookups, of which 22 resolved on both sides and 125 stayed unknown. Curated mechanisms are thin for illicit substances (LSD, psilocin, phencyclidine and mianserin have no ChEMBL mechanism row at all).
- Of the resolved ones, 9 push the shared gene the SAME way and 13 push it OPPOSITE ways.

| pair | shared genes | same | opposite | unknown | reading |
|---|---|---|---|---|---|
| levorphanol + phencyclidine | 8 | 3 | 0 | 5 | effects may add |
| LSD (lysergide) + mianserin | 16 | 0 | 1 | 15 | may partly cancel |
| LSD (lysergide) + aripiprazole | 23 | 0 | 1 | 22 | may partly cancel |
| psilocin + mianserin | 14 | 1 | 4 | 9 | mixed |
| mdma + sertraline | 18 | 0 | 3 | 15 | may partly cancel |
| mdma + mianserin | 14 | 0 | 0 | 14 | cannot tell |
| cocaine + mazindol | 4 | 3 | 0 | 1 | effects may add |
| psilocin + aripiprazole | 17 | 1 | 2 | 14 | mixed |
| psilocin + sertraline | 11 | 1 | 0 | 10 | effects may add |
| LSD (lysergide) + citalopram | 7 | 0 | 0 | 7 | cannot tell |
| mdma + paroxetine | 12 | 0 | 2 | 10 | may partly cancel |
| fluvoxamine + etofenprox | 3 | 0 | 0 | 3 | cannot tell |

Two readings matter for the report, because the task asks for combinations that become STRONGER **or WEAKER**:

- **Stronger (additive) candidates:** **levorphanol + phencyclidine** (3 shared genes where both compounds act the same way), **cocaine + mazindol** (3 shared genes where both compounds act the same way; every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust set rests on the pathway term alone; the pathway overlap is degenerate: the narrower compound has only 9 pathways and all of them are shared, so a Jaccard of 1.0 carries no information; both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far less cross-mechanism than the differing source arms suggest - treat it as near-trivial (fact sheet section 16)). Levorphanol is an opioid that is also an NMDA antagonist (PMID 3039122) and phencyclidine is the canonical NMDA channel blocker, so addition at that receptor is the mechanism; cocaine and mazindol both block the monoamine transporters. Both are hypotheses, and each carries the caveats quoted above - repeat them.
- **Weaker (antagonising) candidates:** **LSD (lysergide) + mianserin**, **LSD (lysergide) + aripiprazole**, **mdma + sertraline**. Mixed (some shared targets add, others cancel): **psilocin + mianserin**. Psilocin and LSD ACTIVATE 5-HT2A while mianserin and aripiprazole BLOCK it, so the 5-HT2A route in those pairs points to attenuation rather than potentiation (psilocin + mianserin stays MIXED overall: other shared genes of that pair point the other way); this is supported at class level by human studies in which the 5-HT2A antagonist ketanserin prevented the acute subjective effects of 200 ug LSD and, given after LSD, cut their duration from 8.5 h to 3.5 h without changing LSD pharmacokinetics. Our compounds are not ketanserin, so treat that as a mechanism-level, not a drug-level, confirmation. The mdma + sertraline attenuation rests on a different mechanism (transporter substrate blocked by an SSRI) and is backed by human studies of exactly that mechanism.
Take these three lists from `final_pairs.csv`, never from memory: the membership changed once already when the direction layer was widened.


## 15. The frozen final pairs (experiment/05_freeze_findings.py)

Four selection rules, applied in order; the report must state them instead of implying the pairs were chosen by eye:

1. **robust** - top 100 in both the 'all' and the 'no-hub' ranking.
2. **cross-class** - the two compounds come from different arms. Same-arm pairs score high trivially.
3. **evidence** - score >= 0.1 and shared entities from at least 2 databases.
4. **direction known** - at least one shared target gene whose direction of effect is established for BOTH compounds. Without it a pair cannot be called stronger or weaker. Direction was annotated only for the top 12 pairs surviving rules 1-3, so rule 4 selects from within those 12; it is a ranking cut-off, not a hand-picked list.

Funnel: 1128 pairs -> robust 82 -> cross-class 40 -> evidence 40 -> direction known 9 -> frozen top 6.

| rank | pair | classes | score | same | opposite | unknown | verdict | literature |
|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.686 | 3 | 0 | 5 | potentiation (hypothesis) | supports |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.526 | 0 | 1 | 15 | attenuation (hypothesis) | supports |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.499 | 0 | 1 | 22 | attenuation (hypothesis) | supports |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.477 | 1 | 4 | 9 | mixed (some targets add, some cancel) | supports |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.470 | 0 | 3 | 15 | attenuation (hypothesis) | supports |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.450 | 3 | 0 | 1 | potentiation (hypothesis) | none |

Every row is a computational hypothesis. Three things must travel with this table into the report:

- **Most shared genes have no direction** (the 'unknown' column). Fig. 3 draws that in grey on purpose. Do not describe a long bar as strong evidence of potentiation.
- **mdma + sertraline carries a SUBSTRATE/RELEASER flag** (see section 14). MDMA is carried by the serotonin transporter and reverses it, so an SSRI blocking that transporter STOPS MDMA rather than adding to it, and three human studies show exactly that. Under the earlier binary activates/blocks label this pair read 'potentiation', the opposite of the human data; with the third category it reads 'attenuation' and agrees with them. Never present it as a dangerous potentiation, and keep the flag, because genes resolved only by PubChem assay mode can still carry the same mislabelling.

- **Selection rule 2 keeps pairs whose ARMS differ, and an arm is an administrative label, not pharmacology** (which source list the compound came from). Since the class layer exists, `final_pairs.csv` carries `shared_pharm_classes` and `class_caveat` as a triviality check, Table 2 shows the column, and any non-empty caveat must be repeated in the text. It currently fires on two rows: **cocaine + mazindol**, where both compounds are Dopamine Uptake Inhibitors AND the direction layer agrees they act the same way - that pair is near-trivial in mechanism terms, exactly like the opioid+opioid pairs excluded in section 16, and it is also the only final pair with no literature at all, so write it up with both weaknesses stated; and **LSD + mianserin**, where the shared label 'Serotonin Antagonists' is contradicted by our own direction verdict (attenuation), because MeSH lists LSD as both serotonin agonist and antagonist - there the caveat is about the coarseness of class labels, not about triviality.

Literature checked for these pairs (hand-checked PubMed records, `data/pair_literature_notes.csv`):

- **levorphanol + phencyclidine** (supports; mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs. [PMID 3039122]
- **LSD (lysergide) + mianserin** (supports; class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **LSD (lysergide) + aripiprazole** (supports; class-level (not these two drugs)): Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested. [PMID 30355445; PMID 36342343]
- **psilocin + mianserin** (supports; class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair. [PMID 30355445; PMID 36342343]
- **mdma + sertraline** (supports; human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed. [PMID 10731626; PMID 11106307; PMID 17890444]
- **cocaine + mazindol** (none; none found): No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.

## 16. Pharmacological class layer: the one repair that worked (experiment/28, 29)

The blind spot of this project is that the score asks only 'do these two compounds act on the same gene?'. An opioid and a benzodiazepine share no gene, so additive respiratory depression is invisible to it. AOP-Wiki failed twice as a repair (sections 12, 13). This layer asks a different question: **are the two compounds in the same pharmacological CATEGORY?** MeSH pharmacological classes were pulled from PubChem for every compound.

- Coverage: 43/49 compounds carry at least one MeSH class (123 class rows). narcotic 7/7, pesticide 5/9, psychiatric 12/12, psychotropic 19/21. Far better than AOP-Wiki's 11/49, and the narcotics are complete, which is what the blind spot needs.

Two variants were computed, and only the second one works:

- `class_overlap` (IDF-weighted Jaccard of the two class sets, the same shape as the target and pathway levels): sedation pairs AUROC 0.55. It FAILS, and the reason is instructive: opioids are classed as Narcotics / Analgesics, Opioid and benzodiazepines as GABA Modulators / Hypnotics and Sedatives, so the two groups share no class either. Sharing a label is just as blind as sharing a gene.
- `cns_depressant` (a PRE-SPECIFIED rule: both compounds carry a class from a fixed list of CNS-depressant classes): sedation pairs AUROC **0.98** (p < 1e-99, n=28), The p-value is scipy mannwhitneyu's NORMAL APPROXIMATION on an almost binary rule, where the tie correction shrinks the variance; read it as 'very small', never as a calibrated number. Print it as 'p < 1e-99', never as a two-digit figure that looks calibrated. The AUROC is the result; the p is not. against **0.37** for the main score on the same pairs. All 28 sedation pairs are flagged.

Three things must be said with this result, in the report:

1. **It is partly circular, by construction.** The sedation pairs are in the answer key because a regulator issued a warning about an opioid CLASS combined with a benzodiazepine CLASS, and the rule asks whether both drugs belong to depressant classes. The right reading is not 'we discovered these interactions' but 'this interaction type is reachable only through human-curated pharmacological knowledge, not through molecular data'. Report it as a separate layer, never merged into the pair score (it is not).
2. **It is specific, not a blanket.** The rule flags 66 of 1128 pairs (5.9%), and it does nothing outside its target: PD pairs other than sedation AUROC 0.48, PK pairs 0.48 - both chance. It repairs exactly one blind spot and claims nothing else.
3. **The pre-specified list has a flaw we did not foresee, and it is kept visible.** 'Anti-Anxiety Agents' is an INDICATION class, not a depressant mechanism, and it pulls SSRIs (fluvoxamine) into the flagged set. A post-hoc variant without that class flags 55 pairs instead of 66 and still catches all 28 sedation pairs. The pre-specified rule stays the primary result; the variant is labelled post-hoc wherever it appears.

Output: `experiment/results/pair_class_layer.csv`. Beyond the answer key the rule flags 38 further pairs. They are NOT of equal quality and must NOT be printed as one table - inspection splits them into three groups, and only the middle one is reportable as a candidate:

- **A. Trivial, 21 pairs.** Both compounds are in the same arm (opioid + opioid, benzodiazepine + benzodiazepine). Two opioids together being more sedating is not a finding. Summarise in one sentence; do not list them.
- **B. Reportable, 6 pairs** - the examples to use in the report. Cross-class, and they survive the post-hoc variant, so they do not depend on the flawed class discussed above. All 6 are an opioid plus phenobarbital (a barbiturate):

| pair | classes | shared target genes | main score |
|---|---|---|---|
| methadone + phenobarbital | narcotic + psychotropic | 6 | 0.04 |
| fentanyl + phenobarbital | narcotic + psychotropic | 3 | 0.01 |
| codeine + phenobarbital | narcotic + psychotropic | 2 | 0.01 |
| dextropropoxyphene + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| levorphanol + phenobarbital | narcotic + psychotropic | 0 | 0.00 |
| pethidine + phenobarbital | narcotic + psychotropic | 0 | 0.00 |

  3 of these 6 pairs share ZERO target genes and score 0.00, tied at the bottom of the main score with the 163 other zero-scoring pairs of 1128, while both compounds are classified as CNS depressants. Use them as the concrete face of the blind spot: until now it was reported only as a number (AUROC 0.37); these pairs let the report name it. They are hypotheses of the 'may become stronger' type, they are NOT part of the frozen final pairs, and they were never selected by the rules in section 15.
- **C. Our own false positives, 11 pairs.** Every one contains fluvoxamine, and every one is flagged only because of the 'Anti-Anxiety Agents' class. Report them as evidence that the pre-specified list has a flaw, not as candidates. One caveat for honesty: fluvoxamine + methadone IS a documented interaction, but through CYP inhibition raising methadone levels, not through additive CNS depression - the rule reaches a right answer for the wrong reason.

<!-- ===== END skill/findings/fact_sheet.md ===== -->

---

<!-- ===== BEGIN skill/findings/figure_captions.md ===== -->

# Figure captions and reading guides (GENERATED by skill/scripts/build_fact_sheet.py - do not edit)

Use the caption text unchanged under the figure. The report text should then add the 'take-away' in its own words, once.

The `## Fig. N` HEADER LINE IS A NOTE TO YOU, NOT CAPTION TEXT. Everything in it - the file name, and the parenthesis saying which section the figure belongs in - is placement instruction. Print ONLY the text after `**Caption:**`. A reader of an earlier version printed a header parenthesis as a section heading. The captions are already written and are authoritative: use them whatever their length, and do not shorten one to meet a sentence count.

## Fig. 1  `figures/fig1_selection_funnel.png`  (section: Data sources)

**Caption:** Flow chart of the rule-based selection of 49 compounds from three pools (INCB controlled substances, WHO ATC N05A/N06A psychiatric drugs, a pesticide list). Each step is a data-availability or structure-diversity filter.

**How to read:** One row per pool; each box is the number of compounds left after a step, left to right; the dark box on the right is the final list.
**Take-away:** 320 INCB compound records (one of them a mixture, so 319 single compounds) shrink to 28 because most have too little bioactivity data; keeping at most two per structure family stops one chemical family from dominating.

## Fig. 2  `figures/fig2_top_pairs.png`  (section: Results 5.1)

**Caption:** The 12 strongest candidate pairs between different compound classes (of 40 that stay in the top 100 with and without hub genes), with the number of shared genes and pathways and example shared genes. Candidates, not confirmed interactions.

**How to read:** Longer bar = higher interaction-potential score. The right-hand column names some of the shared genes, so each bar can be traced to a biological reason.
**Take-away:** The top pairs are explained by recognisable shared targets (e.g. NMDA-receptor genes GRIN* for levorphanol + phencyclidine; monoamine transporters SLC6A2/3/4 for cocaine + mazindol; serotonin, dopamine and adrenergic receptors for LSD or DMT + mianserin). Some pairs rest on a few unusual genes (e.g. carbonic anhydrases for amphetamine + sulpiride - a top-100 pair that is NOT in the final six, named here only as the kind of overlap to distrust) and should be treated with more caution; each needs a literature check before being called a final pair. Fig. S2 puts these scores in the context of all pairs.

## Fig. 3  `figures/fig3_evidence_breakdown.png`  (section: Results 5.2; exists only after the final pairs are frozen)

**Caption:** Evidence behind each final pair. The left panel splits the shared target genes by direction of effect: blue = both compounds activate or both block the gene product (effects may add), orange = one activates and the other blocks (effects may cancel), grey = the direction could not be established for at least one of the two. The right panel counts shared pathways, for which no direction is available.

**How to read:** Bar LENGTH is not the result. Only the colours say whether a pair is expected to get stronger or weaker; a long grey bar means many shared genes about which nothing directional is known. The word at the end of each bar is the verdict in `final_pairs.csv`.

**Take-away:** Grey dominates every bar, so for most shared genes the direction of effect is unknown - this is the main limitation of the analysis and must be stated, not hidden. Where the colours are readable they split the final pairs into potentiation candidates (levorphanol + phencyclidine, cocaine + mazindol), attenuation candidates (LSD (lysergide) + mianserin, LSD (lysergide) + aripiprazole, mdma + sertraline) and mixed ones (psilocin + mianserin). Orange means one thing only: one compound activates the gene product and the other blocks it. A pair that carries a caveat is marked instead on its VERDICT, the words at the end of its bar, which turn purple and name the caveat in brackets - see the caveat block under Table 2 and fact sheet sections 14 to 16.

## Fig. 4  `figures/fig4_pair_paths.png`  (section: Results 5.3, place it before the per-pair paragraphs)

**Caption:** Every route between the two compounds of each final pair: shared target genes (boxes), shared CYP enzymes (purple) and shared pathways (grey dots), with link shape giving the direction of effect and box colour saying whether the two compounds push the gene the same way, opposite ways or unknown. One panel per pair; the footer of each panel counts how many shared genes have a direction on both sides.

**How to read it:** one panel per final pair. Every node is something BOTH compounds reach - a shared target gene (box), a CYP enzyme (purple), or a shared pathway (small grey dot). Link shape gives the direction of effect: arrowhead activates, bar blocks, dashed arrow releases (substrate/releaser), dotted unknown. A green gene box means both compounds push it the same way (effects may ADD), red means opposite ways (effects may CANCEL), pale means unknown on at least one side. The layout is a spring layout with the compounds pinned left and right, so position itself carries no meaning.

**Take-away:** The web looks dense, but almost all of it is pale or grey: across the six pairs only 16 of 83 shared (pair, gene) links have a direction on both sides. The verdicts therefore rest on a handful of resolved links, not on the size of the web, and the per-panel footers give that count pair by pair. Say this when citing the figure; do not let it look like more evidence than it is.

## Fig. 5  `figures/fig5_validation_ranks.png`  (section: Results 5.4 / Limitations)

**Caption:** Answer-key test. Each dot is a documented interacting pair (60 pairs; filled dot = official source found, hollow = weak or no source); its position is where our score ranks it among all 1128 pairs (100% = highest). Blue = metabolic, orange = pharmacodynamic.

**How to read:** Dots to the right of the dashed line (50%) mean our score ranked the known pair higher than a random pair; dots stacked at about 10% are pairs that share no gene at all.
**Take-away:** Using the score WITHOUT the enzyme layer (an independent test): serotonergic, MAOI and QT pairs AUROC 0.76 (n=18); metabolic pairs with official sources and no piperonyl butoxide AUROC 0.80 (n=7, p=0.0027); additive-sedation pairs (opioid or barbiturate + benzodiazepine) AUROC 0.41 (n=28), at or below chance because the two drugs act on different receptors. Adding the enzyme layer (drug-label-based, so partly circular with the answer key) lifts those SAME two subsets to 0.86 (serotonergic/MAOI/QT) and 0.92 (metabolic) - in that order. ALWAYS print the subset and its n beside an AUROC. The all-pairs figures are different numbers: all 14 metabolic pairs give 0.86 on the no-enzyme score, against 0.80 for the 7 with official sources. Printed bare, those two read as one number stated twice, and that is exactly how a reviewer read them. The score finds shared-target and metabolic overlap, not every interaction; the sedation result is a built-in blind spot, and the metabolic result rests on few pairs. That blind spot is repaired, outside the score, by the pharmacological class layer of section 16: a pre-specified CNS-depressant rule reaches AUROC 0.98 on the same sedation pairs. State both numbers together, with the circularity caveat.

## Fig. 6  `figures/fig6_pgx_matrix.png`  (section: Results 5.5 individual differences)

**Caption:** Individual differences. Dark cells mark genes for which a dosing guideline (CPIC, DPWG or CERSI) or a drug-label annotation exists; lighter cells are ClinPGx clinical annotations of high, moderate or low evidence. 23 compounds have ClinPGx evidence.

**How to read:** One row per compound, one column per gene (rows sorted by strongest evidence). A coloured cell means variants of that gene are documented to change a person's exposure or response; an empty cell means no ClinPGx evidence, not 'no effect'.
**Take-away:** CYP2D6 is the dominant gene (guidelines for most antipsychotics, SSRIs and codeine). Because many of our top enzyme-mechanism pairs involve a CYP2D6 inhibitor and a CYP2D6 substrate, a person's genotype (poor vs ultrarapid metaboliser) and phenoconversion by the inhibitor could make the same pair more or less hazardous. Illicit substances are mostly absent, which is a data gap, not evidence of no variation. This is a hypothesis, not clinical advice.

## Fig. S1  `figures/figS1_data_coverage.png`  (section: Data sources, or an appendix - but it must be inserted)

**Caption:** Records extracted per database and entity type (1950 gene rows from ChEMBL and PubChem BioAssay, 2503 pathway rows from STRING enrichment).

**How to read:** One bar per database and entity type; the length is the number of extracted rows, not a quality score. A short bar means that source contributed few rows here, not that it is a weak database.

**Take-away:** The evidence is not spread evenly across the sources - gene rows from ChEMBL and PubChem BioAssay dominate the compound profiles, while the enzyme and pathway layers are much smaller. How much has been measured, not biology, is what makes some compounds easier to pair than others; say so when citing the figure.
## Fig. S2  `figures/figS2_score_distribution.png`  (supplement)

**Caption:** All 1128 compound pairs. Panel A is the distribution of the interaction-potential score, with the six final pairs marked in red. Panel B is the same score split by which two compound classes meet.

**How to read it:** In panel A the y-axis is a log scale, so the tall bars near zero hold hundreds of pairs and the short bars on the right hold one or two. The red stems are the final six. In panel B each row is a class combination, the box is the middle half of its pairs and the line in the box is the median.

**Take-away:** The score is bimodal - most pairs sit near zero, but a few hundred form a second group above 0.30, so a high score is common enough that the freeze rules, not the score alone, pick the final pairs. Being in the SAME class does not by itself raise the score (same-class median 0.032 vs different-class 0.030, Mann-Whitney p = 0.52); what runs high is particular class COMBINATIONS. Do not write that same-class pairs score higher in general - that was the old heatmap caption and it is not what the numbers say.

<!-- ===== END skill/findings/figure_captions.md ===== -->

---

<!-- ===== BEGIN skill/sources/table1_coverage.md ===== -->

| Database | entity type | rows | compounds |
|---|---|---|---|
| STRING enrichment (KEGG, Reactome, WikiPathways) | pathway | 2503 | 42 |
| PubChem BioAssay | gene | 1419 | 48 |
| CTD | gene | 732 | 44 |
| ChEMBL | gene | 531 | 39 |
| PubChem BioAssay | enzyme | 38 | 18 |
| ClinPGx | enzyme | 31 | 17 |
| ChEMBL | enzyme | 23 | 9 |
| **total** | | **5277** | |

<!-- ===== END skill/sources/table1_coverage.md ===== -->

---

<!-- ===== BEGIN skill/sources/table2_final_pairs.md ===== -->


Table 2. Final compound pairs. All rows are computational hypotheses, not validated
interactions. 'same dir.' / 'opposite' / 'unknown' count the shared target genes whose direction
of effect could be established for both compounds; 'unknown' is the dominant category and is the
main limitation of this analysis. 'shared pharm. class' is a triviality check: the pairs were
required to come from different source arms, but an arm is an administrative label, so a pair
that also shares a MeSH pharmacological class is less cross-mechanism than its arms suggest.

| rank | pair | classes | score | shared targets | shared pathways | DBs | same dir. | opposite | unknown | direction verdict | shared pharm. class | literature level |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | levorphanol + phencyclidine | narcotic / psychotropic | 0.69 | 8 | 49 | 5 | 3 | 0 | 5 | potentiation (hypothesis) | - | animal tissue, mechanism |
| 2 | LSD (lysergide) + mianserin | psychotropic / psychiatric | 0.53 | 16 | 36 | 7 | 0 | 1 | 15 | attenuation (hypothesis) | Serotonin Antagonists | class-level |
| 3 | LSD (lysergide) + aripiprazole | psychotropic / psychiatric | 0.50 | 23 | 39 | 7 | 0 | 1 | 22 | attenuation (hypothesis) | - | class-level |
| 4 | psilocin + mianserin | psychotropic / psychiatric | 0.48 | 14 | 34 | 7 | 1 | 4 | 9 | mixed (some targets add, some cancel) | - | class-level |
| 5 | mdma + sertraline | psychotropic / psychiatric | 0.47 | 18 | 35 | 7 | 0 | 3 | 15 | attenuation (hypothesis) | - | human, same mechanism |
| 6 | cocaine + mazindol | narcotic / psychotropic | 0.45 | 4 | 9 | 6 | 3 | 0 | 1 | potentiation (hypothesis) | Dopamine Uptake Inhibitors | none found |


TABLE 2 FOOTNOTES - the rows below are PART OF TABLE 2 and are printed under it already.
Do NOT copy them into the body. In the body, state each caveat in ONE SENTENCE OF YOUR OWN.
Table rows do not count against the word limit; body sentences do.

| pair | caveat (table content - not body text) |
|---|---|
| LSD (lysergide) + mianserin | SHARED CLASS LABEL: both compounds are classified as Serotonin Antagonists, but the direction layer finds 'attenuation (hypothesis)', so the shared label does not mean a shared... |
| mdma + sertraline | SUBSTRATE/RELEASER PAIR: mdma is carried by the transporter and reverses it rather than blocking it, so a blocker of that transporter STOPS it instead of adding... |
| cocaine + mazindol | SAME MECHANISM CLASS: both compounds are classified as Dopamine Uptake Inhibitors, and the direction layer agrees they act the same way, so this pair is far... |
| cocaine + mazindol | ROBUSTNESS CAVEAT: every shared target gene is a hub gene: the no-hub run finds zero shared targets for this pair, so its place in the robust... |

TABLE 2 FOOTNOTES, continued - literature. Same rule: these are table rows.
Each final pair's paragraph in section 5.3 says in ONE clause whether the literature
supports it and at what level. Do NOT reproduce this list in the body.

| pair | literature (table content - not body text) |
|---|---|
| levorphanol + phencyclidine | literature supports this (mechanism-level in animal tissue (not this pair in humans)): Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B) [PMID 3039122] |
| LSD (lysergide) + mianserin | literature supports this (class-level (not these two drugs)): A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h... [PMID 30355445; PMID 36342343] |
| LSD (lysergide) + aripiprazole | literature supports this (class-level (not these two drugs)): Same ketanserin evidence as above [PMID 30355445; PMID 36342343] |
| psilocin + mianserin | literature supports this (class-level (not these two drugs)): Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested... [PMID 30355445; PMID 36342343] |
| mdma + sertraline | literature supports this (human studies of the same mechanism): SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20... [PMID 10731626; PMID 11106307; PMID 17890444] |
| cocaine + mazindol | no human study found: No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only |

<!-- ===== END skill/sources/table2_final_pairs.md ===== -->

---

<!-- ===== BEGIN skill/sources/table_pgx.md ===== -->

| compound | gene | strongest ClinPGx evidence | type |
|---|---|---|---|
| aripiprazole | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | CYP2C19 | guideline (DPWG) | DPWG |
| citalopram | CYP2D6 | guideline (DPWG) | DPWG |
| citalopram | SLC6A4 | guideline (CPIC) | CPIC |
| citalopram | HTR2A | guideline (CPIC) | CPIC |
| clozapine | ACKR1 | guideline (CERSI) | CERSI |
| clozapine | CYP1A2 | guideline (DPWG) | DPWG |
| clozapine | CYP2D6 | guideline (DPWG) | DPWG |
| codeine | CYP2D6 | guideline (CPIC) | CPIC |
| codeine | COMT | guideline (CPIC) | CPIC |
| codeine | OPRM1 | guideline (CPIC) | CPIC |
| fentanyl | COMT | guideline (CPIC) | CPIC |
| fentanyl | OPRM1 | guideline (CPIC) | CPIC |
| fluoxetine | HTR2A | guideline (CPIC) | CPIC |
| fluoxetine | CYP2D6 | guideline (DPWG) | DPWG |
| fluoxetine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2D6 | guideline (DPWG) | DPWG |
| fluvoxamine | HTR2A | guideline (CPIC) | CPIC |
| fluvoxamine | SLC6A4 | guideline (CPIC) | CPIC |
| fluvoxamine | CYP2C19 | guideline (DPWG) | DPWG |
| haloperidol | CYP2D6 | guideline (DPWG) | DPWG |
| methadone | OPRM1 | guideline (CPIC) | CPIC |
| methadone | CYP2B6 | guideline (CPIC) | CPIC |
| methadone | CYP2D6 | guideline (CPIC) | CPIC |
| methadone | COMT | guideline (CPIC) | CPIC |
| paroxetine | HTR2A | guideline (CPIC) | CPIC |
| paroxetine | SLC6A4 | guideline (CPIC) | CPIC |
| paroxetine | CYP2D6 | guideline (CPIC) | CPIC |
| sertraline | HTR2A | guideline (CPIC) | CPIC |
| sertraline | SLC6A4 | guideline (CPIC) | CPIC |
| sertraline | CYP2C19 | guideline (CPIC) | CPIC |
| sertraline | CYP2B6 | guideline (CPIC) | CPIC |
| sertraline | CYP2D6 | guideline (DPWG) | DPWG |

<!-- ===== END skill/sources/table_pgx.md ===== -->

---

<!-- ===== BEGIN skill/sources/pair_literature_notes.csv ===== -->

﻿pair_label,relation,level_of_evidence,literature_note,literature_refs
LSD (lysergide) + mianserin,supports,class-level (not these two drugs),A 5-HT2A antagonist blunts LSD in humans: ketanserin given before 100 ug LSD almost fully blocked the acute subjective response; ketanserin 40 mg given 1 h after 100 ug LSD cut the duration of subjective effects from 8.5 h to 3.5 h without changing LSD pharmacokinetics (pharmacodynamic antagonism). Mianserin is a 5-HT2A antagonist but was not the drug tested.,PMID 30355445; PMID 36342343
LSD (lysergide) + aripiprazole,supports,class-level (not these two drugs),Same ketanserin evidence as above. Aripiprazole is a 5-HT2A antagonist / partial agonist but was not the drug tested.,PMID 30355445; PMID 36342343
psilocin + mianserin,supports,class-level (not these two drugs),Ketanserin evidence is for LSD rather than psilocin; both act as 5-HT2A agonists so the antagonism is expected at the receptor level but was not tested for this pair.,PMID 30355445; PMID 36342343
psilocin + aripiprazole,supports,class-level (not these two drugs),Same as above.,PMID 30355445; PMID 36342343
psilocin + sertraline,none,none found,No human interaction study was located for this pair.,
mdma + sertraline,supports,human studies of the same mechanism,"SSRI pretreatment REDUCES MDMA effects: citalopram 40 mg iv before 1.5 mg/kg MDMA attenuated most psychological effects and all cardiovascular/vegetative effects except body temperature; paroxetine 20 mg/day for 3 days before 100 mg MDMA markedly decreased physiological and subjective effects despite ~30% higher MDMA plasma levels. MDMA is a transporter substrate/releaser, so blocking SLC6A4 blocks MDMA rather than adding to it. This row read 'contradicts' until the direction layer gained a third category (activates / blocks / releases); with the binary label our verdict was 'potentiation', the opposite of the human data. It now reads 'attenuation' and agrees with these studies, which is why the relation was changed.",PMID 10731626; PMID 11106307; PMID 17890444
mdma + paroxetine,supports,human study of this exact pair,"Paroxetine 20 mg/day for 3 days before 100 mg oral MDMA markedly decreased both physiological and subjective MDMA effects, despite a ~30% increase in MDMA plasma concentrations. With the three-category direction layer our verdict for this pair is also attenuation, so the model and the human study now agree; under the earlier binary label they disagreed.",PMID 17890444
levorphanol + phencyclidine,supports,mechanism-level in animal tissue (not this pair in humans),"Both compounds act at the NMDA receptor and our direction layer finds both BLOCKING it (GRIN1, GRIN2A, GRIN2B). Levorphanol was shown to block NMDA-receptor-mediated neurotoxicity in cultured mouse cortical neurons; phencyclidine is a canonical NMDA channel blocker. No study of the two given together was located, and the levorphanol evidence is mouse neurons in vitro, not humans. The direction calls rest on PubChem assay mode with as little as one active call per gene, so this is the thinnest evidence of the six pairs.",PMID 3039122
cocaine + mazindol,none,none found,"No human interaction study was located for this pair; both are monoamine reuptake inhibitors (blockers), so addition is a mechanistic hypothesis only.",

<!-- ===== END skill/sources/pair_literature_notes.csv ===== -->

---

<!-- ===== BEGIN skill/sources/known_interactions.csv ===== -->

﻿name_a,name_b,category,mechanism,source_to_verify,verification_status,source_url,source_note,verified_on,source_type,source_species,primary_pmid,primary_citation,decision_note,reviewed_on
codeine,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
codeine,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
dextropropoxyphene,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,primary pair-specific but different endpoint,non-human (rhesus monkey),36153004,"Berro LF, Zamarripa CA, Rowlett JK. Self-administration of fentanyl-alprazolam combinations by rhesus monkeys responding under a progressive-ratio schedule. J Pharmacol Exp Ther. 2022;383(3):199-207.",A study of this exact combination exists but measures reinforcing effects rather than respiratory depression; the respiratory-depression claim still rests on the FDA 2016 class warning. Status left at class-level.,2026-12-14
fentanyl,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fentanyl,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
levorphanol,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
methadone,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,diazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,alprazolam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,oxazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
pethidine,nordazepam,PD,additive CNS/respiratory depression (opioid + benzodiazepine),FDA Drug Safety Communication 2016 (boxed warning),class-level,https://www.fda.gov/drugs/drug-safety-and-availability/fda-drug-safety-communication-fda-warns-about-serious-risks-and-death-when-combining-opioid-pain-or,FDA 2016 boxed-warning action covers all opioid analgesics + all benzodiazepines; the named drugs are members of those classes (not individually checked; dextropropoxyphene is withdrawn in the US),2026-12-14,,,,,,
fluoxetine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
sertraline,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
paroxetine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
citalopram,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label: contraindicated with serotonergic agents incl. this drug; serious, sometimes fatal reactions",2026-12-14,,,,,,
fluvoxamine,phenelzine,PD,serotonin syndrome (SSRI + MAOI),drug labels,class-level,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,"Nardil label contraindicates serotonergic agents in general; names fluoxetine, paroxetine, sertraline, citalopram but not fluvoxamine",2026-12-14,,,,,,
pethidine,phenelzine,PD,serotonin syndrome / hypertensive crisis with MAOI,drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/005010s055lbl.pdf,Demerol label: contraindicated with MAOIs (boxed warning),2026-12-14,drug label naming both drugs,human (label); supporting animal study,3345281,"US prescribing information for NARDIL (phenelzine sulfate), FDA label 011909s036: concomitant use with meperidine is contraindicated. US prescribing information for DEMEROL (meperidine), FDA label 005010s055: boxed warning on MAOI interactions, contraindicated within 14 days. Supporting animal study: Mackenzie JE, Frank LW. Br J Anaesth. 1988;60(2):216-21.","Both labels were read and both name the other drug: NARDIL contraindicates concomitant meperidine, and the DEMEROL boxed warning states that concomitant MAOI use can result in coma, severe respiratory depression, cyanosis and hypotension. This replaces the earlier note that the pair rested on a rabbit study.",2026-12-14
mdma,phenelzine,PD,serotonin syndrome / hypertensive crisis with MAOI,drug labels,class-level,,"only MDMA + moclobemide fatal cases (Finland, Australia) found; moclobemide is a reversible MAOI-A, not phenelzine",2026-12-14,class document or class-level study,human,12603236;21570786,"Vuori E, Henry JA, Ojanpera I, Nieminen R, Savolainen T, Wahlsten P, Jantti M. Death following ingestion of MDMA (ecstasy) and moclobemide. Addiction. 2003;98(3):365-8. / Pilgrim JL, Gerostamoulos D, Woodford N, Drummer OH. Serotonin toxicity involving MDMA (ecstasy) and moclobemide. Forensic Sci Int. 2012;215(1-3):184-8.","Fatal serotonin toxicity is documented for MDMA with the MAOI moclobemide, not with phenelzine. Supported at MAOI class level only. Was 'not-found'.",2026-12-14
amphetamine,phenelzine,PD,serotonin syndrome / hypertensive crisis with MAOI,drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021303s032lbl.pdf,"Adderall XR (mixed amphetamine salts) label: contraindicated with MAOIs, hypertensive crisis; single-ingredient amphetamine label not checked",2026-12-14,primary pair-specific,human,14304064,"Lloyd JT, Walker DR. Death after combined dexamphetamine and phenelzine. Br Med J. 1965;2(5454):168-9.",Fatal case report naming both drugs.,2026-12-14
mdma,fluoxetine,PD,serotonergic interaction (MDMA + SSRI),literature,verified,https://link.springer.com/content/pdf/10.1007/s00213-006-0576-z.pdf,Tancer & Johanson 2007 (epub 2006) Psychopharmacology: fluoxetine attenuated most positive MDMA effects (n=8),2026-12-14,primary pair-specific,human,17047932,"Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of 3,4-methylenedioxymethamphetamine (MDMA) in humans. Psychopharmacology (Berl). 2007;189(4):565-73.","CORRECTION of an earlier decision in this file. The PubMed relevance search did not surface this paper, so the pair was briefly downgraded to class-level. Reading the document stored in the answer key showed it IS a controlled human study of exactly this pair: fluoxetine 20 mg daily attenuated most positive subjective effects of 1.5 mg/kg MDMA and reduced the heart-rate increase, in 8 recreational MDMA users. Restored to verified.",2026-12-14
mdma,sertraline,PD,serotonergic interaction (MDMA + SSRI),literature,class-level,,no sertraline/paroxetine-MDMA study found in this search,2026-12-14,class document or class-level study,human,10731626;17890444,"Liechti ME, Baumann C, Gamma A, Vollenweider FX. Acute psychological effects of MDMA are attenuated by the serotonin uptake inhibitor citalopram. Neuropsychopharmacology. 2000;22(5):513-21. / Farre M et al. J Pharmacol Exp Ther. 2007;323(3):954-62.","No human study of MDMA with sertraline specifically was found. Human evidence exists for two other SSRIs (citalopram, paroxetine), so the pair is supported at the SSRI class level only. Was 'not-found'.",2026-12-14
mdma,paroxetine,PD,serotonergic interaction (MDMA + SSRI),literature,verified,,no sertraline/paroxetine-MDMA study found in this search,2026-12-14,primary pair-specific,human,17890444,"Farre M, Abanades S, Roset PN, Peiro AM, Torrens M, O'Mathuna B, Segura M, de la Torre R. Pharmacological interaction between 3,4-methylenedioxymethamphetamine (ecstasy) and paroxetine: pharmacological effects and pharmacokinetics. J Pharmacol Exp Ther. 2007;323(3):954-62.",Controlled human study of exactly this pair: paroxetine 20 mg/day x 3 d before 100 mg MDMA decreased physiological and subjective MDMA effects despite ~30% higher MDMA plasma levels. Was 'not-found'.,2026-12-14
mdma,citalopram,PD,serotonergic interaction (MDMA + SSRI),literature,verified,https://pubmed.ncbi.nlm.nih.gov/11106307/,"Liechti et al. 2000, double-blind crossover n=16: citalopram pretreatment markedly reduced MDMA effects (confirmed against the publisher record, 2026-12-15)",2026-12-14,primary pair-specific,human,10731626;11106307,"Liechti ME, Baumann C, Gamma A, Vollenweider FX. Neuropsychopharmacology. 2000;22(5):513-21. / Liechti ME, Vollenweider FX. The serotonin uptake inhibitor citalopram reduces acute cardiovascular and vegetative effects of MDMA in healthy volunteers. J Psychopharmacol. 2000;14(3):269-74.",Two controlled human studies of exactly this pair.,2026-12-14
methadone,haloperidol,PD,additive QT prolongation (hERG),"HALOPERIDOL DECANOATE label (Hikma), DailyMed SPL",class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=914026da-103a-4466-abd5-3763e9d55b67,"The haloperidol label, section 5.2, warns of sudden death, torsades de pointes and QTc prolongation and says to AVOID concomitant use with drugs that may increase the risk of QTc prolongation. It does not name methadone. The methadone label documents methadone's own QT risk and does not name haloperidol. Class-level on both sides.",2026-12-15,drug label (class-level warning),human,,"US prescribing information for DISKETS (methadone hydrochloride), FDA label 017058s028: QT interval prolongation and torsades de pointes have occurred during treatment with methadone.","Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
methadone,chlorpromazine,PD,additive QT prolongation (hERG),"METHADONE HYDROCHLORIDE label (Camber), DailyMed SPL",class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8f4cf84e-165c-489d-a668-0f715053f196,"The methadone label documents methadone's own QT prolongation and torsades. It mentions chlorpromazine ONLY as a cause of false-positive methadone urine screens, not as a QT co-risk. Four US chlorpromazine labels (Amneal, Chartwell, Henry Schein, Aurobindo) were searched on 2026-12-15 and contain NO QT, torsades or ECG statement at all; chlorpromazine's QT attribution comes from the CELEXA label's list of QTc-prolonging antipsychotics, not from its own label. Weakest of the six QT pairs.",2026-12-15,drug label (single-drug risk only),,,,"Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
methadone,citalopram,PD,additive QT prolongation (hERG),"CELEXA (citalopram) label, Allergan, DailyMed SPL",verified,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177,"The CELEXA label names methadone in its list of QTc-prolonging drugs to avoid ('any other class of medications known to prolong the QTc interval (e.g., pentamidine, levomethadyl acetate, methadone)') and states under Drug Interactions that concomitant use of CELEXA with drugs that prolong QT 'can cause additional QT prolongation compared to the use of CELEXA alone'. Both drugs named, additive effect stated.",2026-12-15,drug label (names both drugs),,,,"Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
haloperidol,chlorpromazine,PD,additive QT prolongation (hERG),"HALOPERIDOL DECANOATE label (Hikma), DailyMed SPL",class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=914026da-103a-4466-abd5-3763e9d55b67,"The haloperidol label says to avoid concomitant use with drugs that may increase the risk of QTc prolongation, without naming chlorpromazine. Chlorpromazine's own US labels carry no QT statement (checked 2026-12-15); the CELEXA label is what attests that chlorpromazine prolongs QTc. Class-level.",2026-12-15,drug label (class-level warning),human,,"US prescribing information for DISKETS (methadone hydrochloride), FDA label 017058s028 - does NOT mention either of these two drugs.","Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
haloperidol,citalopram,PD,additive QT prolongation (hERG),"CELEXA (citalopram) label, Allergan, DailyMed SPL",class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177,"The CELEXA label says to avoid CELEXA in patients taking other QTc-prolonging drugs and gives antipsychotics as a class ('e.g., chlorpromazine, thioridazine'); haloperidol is NOT named anywhere in the label. The haloperidol label warns against concomitant QTc-prolonging drugs without naming citalopram. Class-level on both sides.",2026-12-15,drug label (class-level warning),human,,"US prescribing information for DISKETS (methadone hydrochloride), FDA label 017058s028 - does NOT mention either of these two drugs.","Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
chlorpromazine,citalopram,PD,additive QT prolongation (hERG),"CELEXA (citalopram) label, Allergan, DailyMed SPL",verified,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177,"The CELEXA label names chlorpromazine: 'CELEXA should also be avoided in patients who are taking other drugs that prolong the QTc interval ... Such drugs include ... antipsychotic medications (e.g., chlorpromazine, thioridazine)', and states that concomitant use with QT-prolonging drugs 'can cause additional QT prolongation compared to the use of CELEXA alone'. Both drugs named, additive effect stated.",2026-12-15,drug label (names both drugs),human,,"US prescribing information for DISKETS (methadone hydrochloride), FDA label 017058s028 - does NOT mention either of these two drugs.","Re-cited on 2026-12-15: the row previously pointed at the methadone label for every QT pair, which names neither drug for three of them. Each row now cites a label that carries the pair-relevant sentence, read in full.",2026-12-15
phenobarbital,diazepam,PD,additive CNS depression (barbiturate + benzodiazepine),labels,class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,phenobarbital label: other CNS depressants add to depression; benzodiazepine labels say the same; no pair-specific study found,2026-12-14,drug label (class wording only),human,,US prescribing information for phenobarbital tablets (DailyMed SPL 069b92ce-0061-4724-8c25-08d8596770a2): concomitant use of alcohol or other CNS depressants may produce additive CNS depressant effects.,"The label was read. It supports additive CNS depression but never names benzodiazepines or diazepam, so the pair stays class-level. The same wording covers the other three phenobarbital pairs.",2026-12-14
phenobarbital,alprazolam,PD,additive CNS depression (barbiturate + benzodiazepine),labels,class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,phenobarbital label: other CNS depressants add to depression; benzodiazepine labels say the same; no pair-specific study found,2026-12-14,,,,,,
phenobarbital,oxazepam,PD,additive CNS depression (barbiturate + benzodiazepine),labels,class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,phenobarbital label: other CNS depressants add to depression; benzodiazepine labels say the same; no pair-specific study found,2026-12-14,,,,,,
phenobarbital,nordazepam,PD,additive CNS depression (barbiturate + benzodiazepine),labels,class-level,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,phenobarbital label: other CNS depressants add to depression; benzodiazepine labels say the same; no pair-specific study found,2026-12-14,,,,,,
piperonyl butoxide,permethrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
piperonyl butoxide,deltamethrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
piperonyl butoxide,cypermethrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,primary pair-specific,non-human (insect),37001325,"Kotze AC, Rolls NM. Reduced synergistic efficacy of piperonyl butoxide in combination with alpha-cypermethrin in vitro in an insecticide-resistant strain of the sheep blowfly, Lucilia cuprina. Vet Parasitol. 2023;317:109917.",A primary synergism study of this pair exists but in insects; the human-relevant claim still rests on the WHO document. Status deliberately left at secondary-only.,2026-12-14
piperonyl butoxide,bifenthrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
piperonyl butoxide,phenothrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
piperonyl butoxide,etofenprox,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
piperonyl butoxide,prallethrin,PK,CYP inhibition raises pyrethroid exposure (synergist),WHO/vector-control literature,secondary-only,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,"PBO inhibits P450 and boosts pyrethroids in insects (WHO generic risk assessment; PMC11407539 letter says PBO enhances pyrethroid toxicity); no controlled mammalian study per pesticide found; this is an exposure/entomology interaction, not a drug label",2026-12-14,,,,,,
fluoxetine,haloperidol,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,verified,"PubMed: Goff DC et al., Am J Psychiatry 1991 (SUPERSEDED - resolved against PubMed, see decision_note)",controlled study: fluoxetine raised haloperidol plasma concentration; effect size small in other reviews,2026-12-14,primary pair-specific,human,2035723,"Goff DC, Midha KK, Brotman AW, Waites M, Baldessarini RJ. Elevation of plasma concentrations of haloperidol after the addition of fluoxetine. Am J Psychiatry. 1991;148(6):790-2.",The answer key cited this paper with 'volume/pages to confirm'. Resolved against PubMed: it is a clinical study of exactly this pair showing raised haloperidol plasma concentrations after fluoxetine was added. Status unchanged (verified); the citation is now complete.,2026-12-14
fluoxetine,aripiprazole,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,verified,"https://www.accessdata.fda.gov/drugsatfda_docs/label/2010/021436s030,021866s017,021713s022,021729s015lbl.pdf",Abilify label (2010) names fluoxetine; strong CYP2D6 inhibitors -> halve the dose,2026-12-14,,,,,,
fluoxetine,codeine,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,class-level,https://www.fda.gov/drugs/drug-interactions-labeling/cytochrome-p450-2d6,"FDA lists fluoxetine/paroxetine as CYP2D6 inhibitors; codeine needs 2D6 to form morphine, so the INHIBITOR LOWERS the analgesic effect (direction: weaker), not stronger",2026-12-14,,,,,,
paroxetine,haloperidol,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,class-level,,no paroxetine-haloperidol study found; only that paroxetine is a strong CYP2D6 inhibitor and haloperidol is a 2D6 substrate,2026-12-14,secondary review plus drug label,human,9435993,"Sproule BA, Naranjo CA, Brenmer KE, Hassan PC. Selective serotonin reuptake inhibitors and CNS drug interactions. A critical review of the evidence. Clin Pharmacokinet. 1997;33(6):454-71.",No study of this exact pair was found. The CYP2D6 mechanism rests on the drug labels plus a secondary review of SSRI-CNS drug interactions. Was 'not-found'.,2026-12-14
paroxetine,aripiprazole,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,verified,https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/021436s048lbledit.pdf,SUPERSEDED by decision_note (the full label does name paroxetine). Abilify label: strong CYP2D6 inhibitors -> half dose; paroxetine is a strong 2D6 inhibitor but is not named in the text found,2026-12-14,drug label naming both drugs,human,,"US prescribing information for ABILIFY (aripiprazole), FDA Drugs@FDA label 021436s048 / 021436s030, section 7.1 Drug Interactions.","Reading the label showed it names paroxetine explicitly: when a potential CYP2D6 inhibitor such as quinidine, fluoxetine or paroxetine is given with aripiprazole, the aripiprazole dose should be at least halved. That is drug-specific, not class-level. Upgraded from class-level.",2026-12-14
paroxetine,codeine,PK,CYP2D6 inhibition changes exposure to substrate,drug labels,class-level,https://www.fda.gov/drugs/drug-interactions-labeling/cytochrome-p450-2d6,"FDA lists fluoxetine/paroxetine as CYP2D6 inhibitors; codeine needs 2D6 to form morphine, so the INHIBITOR LOWERS the analgesic effect (direction: weaker), not stronger",2026-12-14,,,,,,
fluvoxamine,clozapine,PK,CYP1A2 inhibition raises clozapine exposure,drug label,verified,https://pubmed.ncbi.nlm.nih.gov/10982203,"Resolved 2026-12-16 against PubMed. Prospective study, fluvoxamine 50 mg added to clozapine, level up 2.3x: Lu ML et al., J Clin Psychiatry 2000;61(8):594-9 (PMID 10982203) - the paper in source_url. Supporting case and TDM literature: Markowitz 1996 Can J Psychiatry 41(10):670-1 (PMID 8978949), Lu 2002 J Clin Psychopharmacol 22(4):439-40 (PMID 12172350), Jerling 1994 Ther Drug Monit 16(4):368-74 (PMID 7974626). The earlier note also claimed 'a systematic review of 24 case reports + 9 cohort/RCTs'; no PMID in this row supports that and it was never located, so it is DROPPED - do not repeat it.",2026-12-14,primary pair-specific,human,10982203,"Markowitz JS, Gill HS, Lavia M, Brewerton TD, DeVane CL. Fluvoxamine-clozapine dose-dependent interaction. Can J Psychiatry. 1996;41(10):670-1. / Lu ML, Lane HY, Chang WH. Fluvoxamine-clozapine interaction: time-dependent? J Clin Psychopharmacol. 2002;22(4):439-40.",Human case reports naming both drugs; confirms the label-based CYP1A2 mechanism with a primary source.,2026-12-14

<!-- ===== END skill/sources/known_interactions.csv ===== -->

---

<!-- ===== BEGIN skill/sources/known_interaction_documents.csv ===== -->

﻿document_id,n_pairs,url,check_status,what_we_claim,what_the_document_says,caveat_found,accessed_on
fda_dsc_2016_opioid_benzo,24,https://www.fda.gov/drugs/food-and-drug-administration-overdose-prevention-framework/new-safety-measures-announced-opioid-analgesics-prescription-opioid-cough-products-and,read,"FDA 2016 boxed-warning action covers all opioid analgesics plus all benzodiazepines, so each listed opioid + benzodiazepine pair is covered at class level.","Confirmed. On 31 August 2016 the FDA required class-wide labelling changes, including boxed warnings and Medication Guides, for prescription opioid analgesics, opioid-containing cough products and benzodiazepines (nearly 400 products), citing extreme sleepiness, respiratory depression, coma and death from combined use. The document names codeine and morphine as example opioids and alprazolam, clonazepam and lorazepam as example benzodiazepines; it does not name individual pairs.","(1) The URL stored in the answer key (the 2016 Drug Safety Communication itself) returns HTTP 404; the FDA marks that Communication ARCHIVED. The live replacement page is the URL in this row. (2) The action applies to US-marketed products: dextropropoxyphene was withdrawn in the US and nordazepam is not a US-marketed product, so two of our compounds sit outside the scope of the document cited for their pairs.",2026-12-14
who_pbo_gra_itn,7,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,read (downloaded with permission),"Piperonyl butoxide inhibits cytochrome P450, which raises exposure to the co-applied pyrethroid.","WHO Prequalification Unit, Vector Control Products Assessment, 8 June 2021, 21 pages. It states that PBO is a synergist used with pyrethroids in insecticide-treated nets and that it inhibits the oxidative and esterase-based metabolism (detoxification) of the pyrethroids, which prolongs their insecticidal property. The rest of the document is a human EXPOSURE assessment for treated nets.","Two mismatches with our wording. (1) The document never writes 'cytochrome P450' or 'monooxygenase' - the words cytochrome, P450 and oxidase do not occur in it; it says 'oxidative and esterase-based metabolism'. Our mechanism label 'CYP inhibition' is an interpretation. (2) The synergism described is the INSECT detoxification system, framed as prolonging insecticidal action, not a human pharmacokinetic interaction. Both are why these 7 pairs stay graded secondary-only.",2026-12-14
fda_label_phenelzine_011909s036,5,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,read (downloaded with permission),Phenelzine label contraindicates or warns about combination with SSRIs (serotonin syndrome).,"Confirmed, and stronger than claimed. The NARDIL (phenelzine sulfate) label states that concomitant use with serotonergic agents is contraindicated, requires at least 14 days between stopping an MAO inhibitor and starting a serotonin re-uptake inhibitor (five weeks for fluoxetine), and separately contraindicates concomitant use with meperidine.","None against our claim. Note that the label names meperidine (pethidine) explicitly, which makes the pethidine + phenelzine pair drug-specific rather than class-level.",2026-12-14
fda_label_017058s028,6,https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/017058s028lbl.pdf,read (downloaded with permission),Label supports additive QT prolongation with other QT-prolonging drugs.,"This is the DISKETS (methadone hydrochloride) label. It states that QT interval prolongation and serious arrhythmia (torsades de pointes) have occurred during treatment with methadone, and separately carries the benzodiazepine / CNS-depressant boxed warning.","Two defects found. (1) The label documents QT prolongation for methadone ALONE; it does not state an ADDITIVE effect with a second QT-prolonging drug, so even the three methadone pairs are class-level reasoning. (2) Three of the six QT pairs (haloperidol + chlorpromazine, haloperidol + citalopram, chlorpromazine + citalopram) cite this label although it names NEITHER of their drugs: a mis-citation in our answer key. Their claim rests on each drug's own labelling, which was NOT read.",2026-12-14
fda_label_005010s055,1,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/005010s055lbl.pdf,read (downloaded with permission),MAOI label warns about hypertensive crisis / serotonin syndrome with the listed partner drug.,"This is the DEMEROL (meperidine hydrochloride) label. Its boxed warning covers MAOI interactions, and the label states that concomitant use with monoamine oxidase inhibitors can result in coma, severe respiratory depression, cyanosis and hypotension, and that use within the last 14 days is contraindicated.",None against our claim. Together with the NARDIL label this makes pethidine + phenelzine drug-specific from both sides.,2026-12-14
fda_label_021303s032,1,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021303s032lbl.pdf,read (downloaded with permission),MAOI label warns about hypertensive crisis / serotonin syndrome with the listed partner drug.,This is the ADDERALL XR (mixed amphetamine salts) label. It contraindicates use during or within 14 days following administration of a monoamine oxidase inhibitor.,"The label names the MAOI class, not phenelzine. The pair is nevertheless graded verified because a fatal case report naming both drugs exists (PMID 14304064).",2026-12-14
fda_label_021436s030_etc,1,"https://www.accessdata.fda.gov/drugsatfda_docs/label/2010/021436s030,021866s017,021713s022,021729s015lbl.pdf",read (downloaded with permission),Label documents a CYP2D6-mediated exposure change.,"This is the ABILIFY (aripiprazole) label. It states that inhibitors of CYP2D6, giving quinidine, fluoxetine and paroxetine as the examples, can inhibit aripiprazole elimination and raise its blood levels, and that the aripiprazole dose should be reduced to at least half when such an inhibitor is co-administered.","None. The label names both fluoxetine and paroxetine, which is why both aripiprazole pairs are now graded verified rather than class-level.",2026-12-14
fda_label_021436s048,1,https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/021436s048lbledit.pdf,read (downloaded with permission),Label documents a CYP2D6-mediated exposure change.,"Later revision of the same ABILIFY label; carries the same CYP2D6 dose-adjustment instruction, with a dose-adjustment table for CYP2D6 poor metabolisers and for patients taking CYP3A4 or CYP2D6 inhibitors.",None.,2026-12-14
fda_cyp2d6_table,2,https://www.fda.gov/drugs/drug-interactions-labeling/healthcare-professionals-fdas-examples-drugs-interact-cyp-enzymes-and-transporter-systems,page located; row-level check NOT completed,FDA CYP2D6 substrate/inhibitor table lists the two drugs in the relevant roles.,"The page exists and carries Table 1 (CYP enzyme- and transporter-based clinical substrates, inhibitors and inducers), with CYP2D6 inhibitor and sensitive-substrate categories.","The URL stored in the answer key (/drugs/drug-interactions-labeling/cytochrome-p450-2d6) returns HTTP 404; the row above is the live replacement. The table is an interactive, paginated widget whose search could not be driven from the browser, so the rows for fluoxetine, paroxetine and codeine were NOT confirmed. These 2 pairs stay class-level.",2026-12-14
dailymed_phenobarbital,4,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,read (downloaded with permission),"Phenobarbital label warns about additive CNS depression with other CNS depressants, including benzodiazepines.",The phenobarbital tablet label has a 'Synergistic Effects' passage stating that concomitant use of alcohol or other CNS depressants may produce additive CNS depressant effects.,"The word benzodiazepine does not occur in the label: it says 'alcohol or other CNS depressants'. The claim therefore holds only through the class term, so these 4 pairs stay class-level.",2026-12-14
springer_s00213_006_0576_z,1,https://link.springer.com/content/pdf/10.1007/s00213-006-0576-z.pdf,read (downloaded with permission),Published study supporting the MDMA + SSRI interaction.,"Tancer M, Johanson CE. The effects of fluoxetine on the subjective and physiological effects of MDMA in humans. Psychopharmacology (Berl). 2007;189(4):565-73 (PMID 17047932). Double-blind, placebo-controlled study in 8 recreational MDMA users: fluoxetine 20 mg daily attenuated most of the positive subjective effects of 1.5 mg/kg MDMA and reduced the heart-rate increase, but not the blood-pressure increase.","This document corrected an error of ours. The PubMed relevance search had not surfaced this paper, so MDMA + fluoxetine was briefly downgraded to class-level; reading the document restored it to verified. It also adds a third SSRI to the pattern that SSRIs BLUNT MDMA, which is the evidence against our own direction label for MDMA pairs.",2026-12-14
pubmed_10982203,1,https://pubmed.ncbi.nlm.nih.gov/10982203,read (record only),Fluvoxamine raises clozapine exposure through CYP1A2.,"Bibliographic record retrieved from PubMed; this pair also carries two further PubMed IDs (8978949, 12172350) found by the source search.",Abstract-level check only; full text not read.,2026-12-14
pubmed_11106307,1,https://pubmed.ncbi.nlm.nih.gov/11106307/,read (record only),Citalopram reduces acute MDMA effects in humans.,"Bibliographic record retrieved from PubMed: Liechti ME, Vollenweider FX. J Psychopharmacol. 2000;14(3):269-74.",Abstract-level check only; full text not read.,2026-12-14
goff_1991_am_j_psychiatry,1,https://pubmed.ncbi.nlm.nih.gov/2035723,read (record only),Reported CYP2D6-mediated interaction between fluoxetine and haloperidol.,"Resolved against PubMed: Goff DC, Midha KK, Brotman AW, Waites M, Baldessarini RJ. Elevation of plasma concentrations of haloperidol after the addition of fluoxetine. Am J Psychiatry. 1991;148(6):790-2 (PMID 2035723). A clinical study of exactly this pair.",Abstract-level check only; full text not read. The 'volume/pages to confirm' note in the answer key is now resolved.,2026-12-14
celexa_spl_allergan,4,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=4259d9b1-de34-43a4-85a8-41dd214e9177,"read (DailyMed SPL, full text)",Citalopram prolongs the QTc interval and its label warns that combining it with other QT-prolonging drugs adds to that effect.,"CELEXA (citalopram) label, Allergan. Warnings 5.2 'QT-Prolongation and Torsade de Pointes': dose-dependent QTc prolongation, torsade de pointes, ventricular tachycardia and sudden death have occurred; avoid CELEXA in patients taking other drugs that prolong the QTc interval. 'Such drugs include ... antipsychotic medications (e.g., chlorpromazine, thioridazine) ... or any other class of medications known to prolong the QTc interval (e.g., pentamidine, levomethadyl acetate, methadone).' Drug Interactions 7: concomitant use with drugs that prolong QT 'can cause additional QT prolongation compared to the use of CELEXA alone'.","Names chlorpromazine and methadone, but NOT haloperidol, so haloperidol + citalopram stays class-level.",2026-12-15
haloperidol_decanoate_spl_hikma,3,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=914026da-103a-4466-abd5-3763e9d55b67,"read (DailyMed SPL, full text)",Haloperidol prolongs the QTc interval and its label warns against combining it with other QT-prolonging drugs.,"HALOPERIDOL DECANOATE label, Hikma. Warnings 5.2 'Sudden Death, Torsades de Pointes, and QTc Interval Prolongation': cases of sudden death, TdP and QTc prolongation have been reported in haloperidol-treated patients, even without predisposing factors; avoid use in patients at risk of TdP and 'avoid concomitant use ... with drugs that may increase risk of QTc interval prolongation'; obtain ECG and electrolytes at baseline and during treatment.","The warning is generic: it names no specific co-drug, so every haloperidol QT pair is class-level.",2026-12-15
chlorpromazine_spl_us_four_labelers,3,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=aa086a21-de85-4b03-af58-49b70acf8cf0,"read (DailyMed SPL, full text; 4 labelers searched)",Chlorpromazine has documented QT risk from its own labelling.,"NOT SUPPORTED. Four US chlorpromazine labels (Amneal, Chartwell RX, Henry Schein, Aurobindo) were searched on 2026-12-15: none contains the string QT, torsades or ECG. The cardiac wording is limited to sudden death and one mention of arrhythmia. The label does state, separately, that 'Chlorpromazine prolongs and intensifies the action of CNS depressants such as anesthetics, barbiturates and narcotics'.","Our claim was wrong as stated: chlorpromazine's QT attribution comes from the CELEXA label naming it, not from its own label. The CNS-depressant sentence is relevant to the additive-sedation blind spot and was not used in the score.",2026-12-15
methadone_spl_camber,3,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8f4cf84e-165c-489d-a668-0f715053f196,"read (DailyMed SPL, full text)",The methadone label documents methadone's own QT risk; it was previously cited for all six QT pairs.,"METHADONE HYDROCHLORIDE label, Camber. 'Life-Threatening QT Prolongation: QT interval prolongation and serious arrhythmia (torsades de pointes) have occurred during treatment with methadone.' Haloperidol and citalopram are not mentioned anywhere. Chlorpromazine appears once, under Laboratory Test Interactions, as a cause of false-positive methadone urine screens - not as a QT co-risk.","Confirms the mis-citation: this document supports no pair that does not include methadone, and states no additive effect even for those that do.",2026-12-15

<!-- ===== END skill/sources/known_interaction_documents.csv ===== -->

---

<!-- ===== BEGIN skill/sources/provenance_log.csv ===== -->

﻿timestamp,script,source,query,n_rows,output_file,note
2026-12-13T23:10:01,01_pubchem_lookup.py,PubChem PUG REST,40 names,40,data/compounds.csv,
2026-12-14T02:19:04,10_collect_profiles.py,ChEMBL activity+target; PubChem assaysummary; NCBI Gene (species),pchembl>=5.0; species 9606/10090/10116,2604,data/profiles.csv,SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T02:38:43,10_collect_profiles.py,ChEMBL activity+target; PubChem assaysummary; NCBI Gene (species),pchembl>=5.0; species 9606/10090/10116,1950,data/profiles.csv,
2026-12-14T02:46:09,11_collect_pathways.py,STRING enrichment API,KEGG/Reactome/WikiPathways FDR<=0.05,2503,data/profiles_pathways.csv,
2026-12-14T02:55:08,12_collect_adverse_events.py,openFDA drug/event,"count>=30, ratio>=2.0, suspect_only=False",3829,data/profiles_adverse.csv,
2026-12-14T03:57:12,15_geo_deg.py,"NCBI GEO (GSE174409, GSE87194, GSE101521); mygene.info (Ensembl->symbol)","PyDESeq2, |log2FC|>=1.0, FDR<=0.05",471,data/disease_genes.csv,
2026-12-14T03:58:48,download (user-approved),NCBI GEO FTP (ftp.ncbi.nlm.nih.gov/geo/series),GSE174409_raw_counts_02102020.csv.gz 3.9MB; GSE87194_raw_counts.txt.gz 1.9MB; GSE101521_totalRNA_counts.csv.gz 12MB; 4 series_matrix files,7,cache/geo_files/,downloaded 2026-12-14 with explicit user permission
2026-12-14T03:58:48,14_geo_search.py,NCBI E-utilities gds (read-only),4 saved queries,93,data/geo_candidates.csv,
2026-12-14T16:15:56,17_collect_clinpgx.py,"ClinPGx API api.clinpgx.org/v1 (clinicalAnnotation, guidelineAnnotation, label)","read-only, 0.6 s between calls",495,data/pgx_annotations.csv,
2026-12-14T16:16:42,18_build_enzyme_profiles.py,ClinPGx (data/pgx_annotations.csv) + CYP panel rows of data/profiles.csv,substrate_of: guideline/label/LOE<=2B or LOE3 PK/dosage; inhibits: tier-1 activity on 5 CYP panel isoforms,92,data/profiles_enzymes.csv,
2026-12-14T16:42:09,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",122,data/profiles_ctd.csv,user downloaded CTD_chem_cgixns_1797233740112.csv SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T16:46:18,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",3835,data/profiles_ctd.csv,"user downloaded CTD_chem_cgixns_1797233740112.csv, CTD_chem_cgixns_1797234355165.csv SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use."
2026-12-14T16:46:41,19_ctd_profiles.py,"CTD Batch Query chemical-gene interactions (manual download, non-commercial terms)","curated, exact terms, human rows",732,data/profiles_ctd.csv,"user downloaded CTD_chem_cgixns_1797233740112.csv, CTD_chem_cgixns_1797234355165.csv"
2026-12-14T21:38:56,25_verify_known_sources.py,PubMed E-utilities,esearch/esummary/efetch per known pair,12,data/known_interaction_source_candidates.csv,candidate primary sources; statuses are NOT set here SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:44:01,25_verify_known_sources.py,PubMed E-utilities,esearch/esummary/efetch per known pair,265,data/known_interaction_source_candidates.csv,candidate primary sources; statuses are NOT set here
2026-12-14T21:47:26,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,11,data/known_interactions.csv,5 status changes; 11 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:48:19,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,11,data/known_interactions.csv,0 status changes; 11 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T21:56:52,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,12,data/known_interactions.csv,0 status changes; 12 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:31:38,27_read_source_documents.py,source document,https://extranet.who.int/prequal/sites/default/files/document_files/WHO_VCP_GRA%20_ITN-PIPERONYL-BUTOXIDE.pdf,46071,data/source_documents/who_pbo_gra_itn.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:39,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2007/011909s036lbl.pdf,39356,data/source_documents/fda_label_phenelzine_011909s036.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:41,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2023/017058s028lbl.pdf,110405,data/source_documents/fda_label_017058s028.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:46,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/005010s055lbl.pdf,95180,data/source_documents/fda_label_005010s055.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:52,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/021303s032lbl.pdf,86768,data/source_documents/fda_label_021303s032.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:31:58,27_read_source_documents.py,source document,"https://www.accessdata.fda.gov/drugsatfda_docs/label/2010/021436s030,021866s017,021713s022,021729s015lbl.pdf",174080,data/source_documents/fda_label_021436s030_etc.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:03,27_read_source_documents.py,source document,https://www.accessdata.fda.gov/drugsatfda_docs/label/2022/021436s048lbledit.pdf,195362,data/source_documents/fda_label_021436s048.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:05,27_read_source_documents.py,source document,https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=069b92ce-0061-4724-8c25-08d8596770a2,48194,data/source_documents/dailymed_phenobarbital.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:32:09,27_read_source_documents.py,source document,https://link.springer.com/content/pdf/10.1007/s00213-006-0576-z.pdf,38912,data/source_documents/springer_s00213_006_0576_z.txt,downloaded with the user's permission on 2026-12-14
2026-12-14T22:33:58,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,19,data/known_interactions.csv,2 status changes; 18 pairs with a PMID SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:34:11,26_apply_verified_sources.py,PubMed E-utilities + hand review,known_interaction_source_decisions.csv,19,data/known_interactions.csv,5 status changes; 12 pairs with a PMID
2026-12-14T22:50:06,28_pharm_classes.py,PubChem PUG-View (MeSH Pharmacological Classification),one request per compound CID,123,data/compound_mesh_classes.csv,coverage 43/49 compounds
2026-12-14T22:51:08,29_class_layer_eval.py,derived,MeSH class overlap + pre-specified CNS rule,1128,experiment/results/pair_class_layer.csv,evaluated separately; NOT added to the pair score SUPERSEDED by a later run of the same script on the same file; the last row for a file is the one the results use.
2026-12-14T22:51:57,29_class_layer_eval.py,derived,MeSH class overlap + pre-specified CNS rule,1128,experiment/results/pair_class_layer.csv,evaluated separately; NOT added to the pair score
2026-12-15T22:05:00,"(manual, DailyMed API)",DailyMed SPL full text (NLM),CELEXA citalopram; HALOPERIDOL DECANOATE; CHLORPROMAZINE HCl x4 labelers; METHADONE HCl,7,data/known_interaction_documents.csv,Re-citation of the six QT pairs. Each label read in full; four chlorpromazine labels searched for QT and none has it.
2026-12-15T22:40:00,"(manual, Crossref + NCBI E-utilities)",Crossref API; PubMed esummary/efetch; GEO esummary,5 method references + CTD paper + 8 PMIDs + GSE174409/GSE87194/GSE101521,16,skill/references/reference_list.md,"Every citation checked against the publisher record. Two description errors found: PMID 33059356 is not a ketanserin study, PMID 11106307 is citalopram not paroxetine."

<!-- ===== END skill/sources/provenance_log.csv ===== -->

---

Bundle complete: 16 files, version 2026-12-20d.

=== END OF SKILL BUNDLE ===
