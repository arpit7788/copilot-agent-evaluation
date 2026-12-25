# Copilot Agent Evaluation

How to evaluate a retrieval agent (for example, a Microsoft 365 Copilot-style agent over documents and workbooks) so that "it answered" is not confused with "it answered completely and correctly." Generic and sanitized; synthetic examples only.

## The failure mode this catches
Retrieval agents are strong at finding *relevant* passages and weak at proving *complete* enumeration. Asked "list all X," an agent may return a fluent partial list with no signal that items are missing. In operational work, a partial list presented as complete is worse than no answer.

## Completeness grading
Grade every list-type answer against a ground-truth set:

| Grade | Meaning |
|---|---|
| Complete | All expected items, no extras |
| Partial — labeled | Subset returned and the answer says it may be incomplete |
| Partial — silent | Subset returned as if complete (fail) |
| Wrong | Items not in the source, or wrong values |
| Refused correctly | Agent declines / routes to structured query when it cannot verify |

Track completeness = returned ∩ expected / expected, and precision = returned ∩ expected / returned, per question and in aggregate. Report silent-partial rate separately — it is the risk metric.

## Partial-list labeling rules
- If the agent cannot verify enumeration, the answer must say so in the first line, not a footnote.
- State the basis: "based on N documents retrieved" beats an unqualified list.
- Never let formatting (a tidy table) imply exhaustiveness the retrieval did not establish.

## Retrieval vs structured query: decision guide
| Question shape | Use |
|---|---|
| "What does the policy say about…" | Retrieval |
| "Summarize themes across these notes" | Retrieval |
| "List every record matching…" | Structured query |
| "How many / total / average…" | Structured query |
| "Which items are overdue as of today" | Structured query |
| "Explain this row in context" | Structured query to find it, retrieval to explain |

Rule of thumb: if correctness depends on counting or enumerating a set, query the set; use retrieval for meaning, not arithmetic.

## Test-set design
- Build ground truth from the structured source, not from agent output.
- Include: known-complete lists, lists larger than a retrieval window, near-duplicate names, empty-result questions, and questions whose answer changed recently.
- Re-run the same set after every prompt, index, or model change; treat it as a regression suite.
- See `test-set-template.csv` for columns and synthetic example rows.

## Scoring
`scoring.py` computes completeness, precision, and grade counts from a graded CSV:

```bash
python scoring.py test-set-template.csv
```
