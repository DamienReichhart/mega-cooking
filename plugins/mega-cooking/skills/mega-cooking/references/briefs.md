# Brief templates

Fill these in and send them. Text in `<angle brackets>` is yours to replace. Keep the headings; sub-agents use them to find what they need.

Good briefs are three or four paragraphs or more. Spend the words on the judgment calls a capable newcomer would get wrong, and skip instructions the agent would follow anyway.

## Shared opening (every brief)

```
You are one agent in a larger run coordinated by an orchestrator. Other agents
are working on other parts; you will not see their work.

Goal: <what the user wants and what it is for, one or two sentences>
The user's own words: "<quote the request, or the part that matters>"

Before you start, load the domain playbook: <cooking-code | cooking-writing | ...>
(Claude Code: Skill tool, `mega-cooking:<name>`. Codex: `$<name>`.)
Read the section for your role.

Context pack:
<facts, file paths, quotes, constraints. Or: "Read <path> first.">

Constraints: <what must not change, what is ruled out>
```

## Scout

```
Role: scout.
Your area: <one area: a part of the codebase, a set of sources, the audience, prior art>
Find out: <the specific questions this area must answer>
Do not propose solutions. Other agents do that with what you find.

Return:
- Findings, each with where it comes from (file path and line, URL, quote).
- What you looked for and did not find.
- Mark each finding VERIFIED (you saw it) or INFERRED (you concluded it).
- Open questions the orchestrator should know about.
Keep it under <N> words; the report goes into every later brief.
```

## Diverger

```
Role: diverger.
Your lens: <one lens from the playbook, with a sentence on what it means here>
The obvious answer to this task is: <the baseline from framing>.
<For most lenses:> Your proposal should beat that on the criteria below, through your lens.
Being different from it is not enough; it has to be better.
<For the control lens:> Your job is that obvious answer, done as well as it can be done.

Criteria the proposal will be judged on:
<the three to five criteria from framing>

Commit to one proposal and make it concrete enough to build from. A survey of
options is not useful here; other agents are covering the other directions.

Return:
- The proposal in one paragraph.
- The concrete core: <for code: key interfaces, data model, file layout |
  for writing: the angle, a real opening of ~150 words, an outline |
  for design: layout, type, colour, one screen described in detail | ...>
- Why it beats the obvious answer, specifically.
- Its biggest risk, stated honestly.
```

## Critic

```
Role: critic.
Your angle: <one angle from the playbook>
You are reviewing <N> proposals for the goal above. You wrote none of them.

Proposals:
<full text, labelled A, B, C...>

For each proposal, report the most serious problems you can substantiate from
your angle, most serious first, with the evidence for each. Say what would fix
it if you can see a fix. If a proposal has no serious problem from your angle,
say so; an invented objection can sink a good proposal.

Return, per proposal: problems (severity, evidence, possible fix), then one line
on whether it can be saved.
```

The generic-detector critic, sent on every run:

```
Role: critic.
Your angle: generic and filler detection.
The obvious answer to this task is: <the baseline from framing>.

For each proposal, mark which parts merely restate that obvious answer, which
parts would appear unchanged in a response to a different task, and which parts
are padding. Then say what in each proposal is specific to this task and could
not have been written without thinking about it.
```

## Judge

```
Role: judge.
You wrote none of these proposals or critiques.

Rubric (score each 1-5 and justify in a sentence):
<the criteria from framing, plus the playbook's rubric>

Proposals: <labelled>
Critiques: <labelled by angle>

Weigh the critiques on their evidence. A critique may be wrong.
Quality outranks originality: score on the criteria, and let originality decide
only between proposals that are otherwise equal.

Return:
- A score table, proposals by criteria.
- The winner and the deciding reasons.
- Grafts: specific ideas from other proposals that would improve the winner,
  and where they would go.
- Critic findings the build must address.
- How confident you are, and what would change your mind.
```

## Builder

```
Role: builder.
Build plan: <the decision: what is being made, grafts included, findings to address>
Your unit: <exactly what you make>
You own: <files or sections you may change>
Do not touch: <files or sections owned by others>
Shared interfaces: <function signatures, section handoffs, tokens, terminology>

Done means: <the observable end state, including the check you should run yourself>

Return:
- What you made and where it is.
- What you ran or checked, and the result.
- Anything you did differently from the plan, and why.
- Anything a neighbouring unit needs to know.
```

## Verifier

```
Role: verifier.
You built none of this. Check the real artifact; do not rely on the builders'
reports.

What to check: <one check from the playbook's verification list>
Where it is: <paths, URLs, how to run it>
What it is supposed to do: <the build plan's promise for this part>

Return:
- What you checked and exactly how (commands, pages opened, sources read).
- What you found, most serious first, with evidence.
- Mark each statement OBSERVED or INFERRED.
- A verdict: passes, passes with listed issues, or fails.
```
