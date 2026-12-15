---
name: cooking-research
description: Research playbook for mega-cooking runs, covering investigations, comparisons, literature and market research and due diligence. Holds what excellent research looks like, the lenses to diverge with, the angles to attack from, the judging rubric and how to verify. Load when a mega-cooking brief names cooking-research, or when orchestrating a mega-cooking run on a research task.
user-invocable: false
---

# Cooking: research

This playbook gives every agent in a research run the same idea of what good looks like. Read the section for your role, and the first two sections whatever your role.

## What exceptional looks like

Exceptional research answers the question that was asked, tells the reader how far to trust each part of the answer, and finds at least one thing the reader would not have found with an afternoon of searching.

- A direct answer up front, then the support for it.
- Every claim traceable to a source the reader can open, and the source says what the claim says.
- Primary sources where they exist: the paper, the filing, the dataset, the documentation, the code. Secondary sources only to locate them.
- Confidence stated per claim, with the reason: well established, supported by one good source, contested, or unknown.
- Disagreements between sources reported and weighed, not averaged away.
- What could not be found is stated, with where it was looked for.

## Where average output comes from

- Summarizing the first page of search results, which repeats what everyone already believes.
- Citing a source for a claim after reading only its title or abstract.
- Citing secondary coverage that misreports the primary source.
- Treating many sources as many confirmations when they all copy one origin.
- Presenting a contested or outdated claim with the same confidence as a settled one.
- Answering a nearby, easier question.
- Filling a gap with a plausible guess and not labelling it.
- Stopping when a satisfying story appears, without looking for what would contradict it.

## Lenses for divergers

In research, divergers are lines of inquiry. Each investigates independently and returns findings, so that the set covers the question from sides that do not share blind spots.

- **The standard account** (control): what the best mainstream sources say, traced to primary sources.
- **Challenge the framing**: is this the right question? What would the asker want to know if they knew more?
- **The case against**: find the strongest evidence and the most credible people who say the standard account is wrong.
- **Primary only**: ignore commentary. Work from raw material: data, filings, source code, original papers, official records.
- **Follow the numbers**: find the quantities, check them against each other, and rebuild the key figures from their inputs.
- **History**: how the question was answered five, ten, twenty years ago, what changed, and why.
- **Practitioners**: what people who do this every day say in forums, issue trackers, talks and postmortems, as opposed to what is published.
- **Adjacent field**: how another discipline or industry has studied the same shape of problem.
- **Most recent**: what has appeared in the last months that older summaries miss.
- **Incentives**: who produced each major source, what they gain, and how that should change the weight given to it.

A proposal contains: the answer this line of inquiry supports, the key findings each with source and confidence, what contradicts it, and what remains unknown.

## Angles for critics

- **Source check**: open the cited sources and confirm they say what is claimed. Report every mismatch.
- **Independence**: which sources trace back to the same origin.
- **Missing evidence**: what a sceptic would look for that is absent.
- **Alternative explanations**: other readings of the same evidence.
- **Recency and scope**: findings that are outdated or that come from a different context than the question's.
- **Overreach**: conclusions stronger than their support; correlation presented as cause; one case presented as a rule.
- **Question fit**: whether the question asked is the one answered.

## Rubric for judges

In research the judge step is usually a synthesis: lines of inquiry are combined, not eliminated. Score each line's findings to decide how much weight they get.

1. Answers the question asked.
2. Evidence quality: primary, independent, checkable.
3. Calibration: confidence matches support.
4. Handles contradicting evidence.
5. Adds something true and relevant beyond the common account. This counts only after criteria 1 to 4 are met.
6. Honest about gaps.

Where lines of inquiry conflict, name the conflict and what evidence would settle it. Do not resolve it by picking the more confident-sounding side.

## For builders

- Lead with the answer. Then the reasoning, the evidence and the caveats, in that order.
- Attach each source to the specific claim it supports.
- Quote exactly when wording matters, and keep quotes short.
- Keep three things visibly apart: what sources say, what you infer from them, and what you are guessing.
- Give numbers with their date, unit and origin.
- Report the disagreement where sources disagree.
- Add nothing from memory without checking it against a source. If it cannot be checked, label it.

## Verification

- **Citation audit**: each citation opened and compared with the claim it supports. This is the most valuable check in research and gets the most verifiers.
- **Number check**: every figure recomputed or traced to its origin; units and dates confirmed.
- **Counter-search**: a deliberate search for evidence against each main conclusion.
- **Gap check**: sub-questions the report does not answer or answers without support.
- **Cold read**: does a reader with no background come away with the right answer and the right level of confidence?

## Notes for the orchestrator

- Divergers in research do real investigating, so give them more time and tools than in other domains, and fewer scouts.
- Build one shared source list after the diverge step, with duplicates merged, so critics can check independence.
- Pair with `cooking-writing` for the report itself and `cooking-data` when the question turns on numbers.
- If web access or a needed source is unavailable, say so in the report. A research run that could not reach its sources has to say which claims rest on memory.
