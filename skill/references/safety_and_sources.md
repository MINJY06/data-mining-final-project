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
