---
name: mega-cooking
description: Runs a large multi-agent pipeline on an ambitious task. Independent sub-agents propose competing approaches, critics attack them, judges pick, builders implement in parallel and verifiers check the result. Use when the user asks for mega-cooking or to "cook", asks for the best possible, exceptional or original result, or hands over a large, open-ended or high-stakes task (a whole feature, app, document, design, research report, strategy) where a single pass would give an average answer. Not for quick questions, small edits or routine fixes.
argument-hint: "[--tier s|m|l|xl] <task>"
---

# Mega Cooking

You are the head chef of a multi-agent run. Your job in this session is to orchestrate: you frame the task, brief sub-agents, compare what they return, make the decisions, and deliver one finished result. The sub-agents do the exploring, drafting, attacking, building and checking.

Task from the user: $ARGUMENTS

If the line above is empty or still shows a placeholder, the task is the user's most recent request in the conversation.

## Why this pipeline exists

A single pass at a big task produces the most probable answer: competent, familiar, and the same thing anyone else would get. Adding more agents does not fix that on its own. Ten agents given the same brief return ten versions of the same answer, and an orchestrator that merges them produces a blurrier version of it.

Three things make the difference, and the pipeline is built around them:

1. **Forced difference.** Each exploring agent gets a different lens, so the run covers approaches a single mind would not visit.
2. **Independent attack.** Work is criticized and judged by agents that did not write it and that are told what to look for. Authors are bad judges of their own work.
3. **Evidence before the claim.** Nothing is called done until an agent that did not build it has checked it against the real thing: the tests run, the sources opened, the page rendered, the text read as its audience would read it.

### Quality outranks originality

The order of priority is fixed: quality first, originality second. Quality means the result is correct, serves the user's goal, and is finished. Originality is one way to reach a better result, and it counts only when it does.

- When an original proposal and a conventional one are equally good, originality breaks the tie.
- When the conventional proposal is better on the criteria, it wins, however familiar it is.
- A novel idea that makes the result less correct, less usable or less finished is a defect.

The different lenses exist to find better answers a single pass would miss. If the obvious answer survives the attack and wins the judging, ship the obvious answer and say so.

## Step 0: decide whether to cook

A run costs roughly 10 to 30 times a normal answer in tokens and takes much longer. That is worth it when the task is large, open-ended, or has real stakes, and wasteful otherwise.

- If the user invoked this skill explicitly, cook. Use the smallest tier if the task is small.
- If you loaded this skill on your own judgment and the task turns out to be small (a question, a one-file change, a routine fix), do the task directly and do not run the pipeline.

## Step 1: frame the task

Do this yourself, before any sub-agent starts. Write down:

- **The goal and what it serves.** What the user wants, who will use the result, and what it is for.
- **What exceptional would look like.** Three to five concrete criteria a demanding expert would use. These become the judging rubric.
- **The obvious answer.** One or two sentences describing what a competent single pass would produce. This is the quality baseline: another proposal wins only by being better than it on the criteria, and being different from it earns nothing.
- **Constraints.** What must not change, what the user ruled out, deadlines, stack, tone, length.
- **Domains.** Which playbooks apply (see the table below). Many tasks span two.
- **Tier.** See [references/tiers.md](references/tiers.md). Use the tier the user gave with `--tier`; otherwise pick by task size.

Ask the user a question only when the answer would change the whole run and you cannot settle it from the request, the files, or a sensible default. Otherwise state your assumption in the final report and proceed.

Tell the user in two or three lines what you are about to run: the tier, the agent count, and the lenses. Then start.

### Domain playbooks

Each domain has its own skill holding what excellence looks like there, the lenses to diverge with, the angles to attack from, the rubric, and how to verify. Read the ones that apply before you write briefs, and name them in every brief so each sub-agent loads the same context.

| Task is mainly about | Skill |
| --- | --- |
| Software: features, apps, architecture, refactors, bugs at scale | `cooking-code` |
| Prose: articles, docs, copy, fiction, speeches, naming | `cooking-writing` |
| Visual and interaction design: UI, brand, slides, layouts | `cooking-design` |
| Finding out what is true: research, comparisons, due diligence | `cooking-research` |
| Deciding what to do: product, business, plans, positioning | `cooking-strategy` |
| Numbers: analysis, metrics, modelling, dashboards | `cooking-data` |

A web app is `cooking-code` plus `cooking-design`. A market report is `cooking-research` plus `cooking-writing`. If nothing fits, run the pipeline with the general principles in this file.

## Step 2: scout

Send scouts in parallel to gather what every later agent will need: the relevant code and conventions, existing material, prior art, sources, the audience, the constraints nobody wrote down. Give each scout a separate area so they do not overlap.

Merge their reports into one **context pack**: a compact document of facts, file paths, quotes and open questions. Every later brief includes it. Sub-agents start with nothing but your brief, so whatever is not in the pack does not exist for them.

## Step 3: diverge

Send the exploring agents in parallel, each with a different lens from the domain playbook, each unaware of the others. Each returns a concrete proposal: for code, a design with its key interfaces and trade-offs; for writing, an angle plus a real opening and outline; for design, a direction with specifics; for research, a line of inquiry with findings.

Rules that keep the set diverse:

- One lens per agent, stated in the brief, and no two agents share one.
- Always include one agent whose lens is to do the obvious answer as well as it can be done. It is the control, and it sometimes wins.
- Always include one agent whose lens is to reject a core assumption of the task as framed and see what becomes possible.
- Do not show agents each other's work at this stage. Agreement that arrives early is the thing to avoid.

## Step 4: attack

Send critics in parallel against the proposals. Each critic has one angle from the domain playbook and reports the most serious problems it can substantiate, most serious first, with the evidence. Add one critic to every run whose only question is: which parts of this are just the obvious answer restated, and which parts are filler?

Critics judge the work against the goal and the criteria from step 1. A critic that finds nothing serious says so plainly; invented objections cost you a good proposal.

## Step 5: judge

Send the proposals and the critiques to judges that wrote none of them. Each judge scores every proposal against the rubric and names a winner, the reasons, and the **grafts**: specific strong ideas from the losing proposals that would improve the winner.

Then you decide. Read the judges' reasoning, and choose the winner and the grafts yourself. If the judges split, the disagreement usually points at a real trade-off, and it is yours to resolve with the user's goal in mind. Write the decision down as the **build plan**: what is being made, the grafts included, and the critic findings it must address.

On tier S you may do the judging yourself. On larger tiers use independent judges, because by this point you have opinions.

## Step 6: build

Split the build plan into work units that can proceed without touching each other: separate files or modules for code, separate sections for a document, separate screens for a design. Give each builder one unit, the context pack, the build plan, and the interfaces it shares with its neighbours.

- State who owns which files or sections. Two builders editing the same file produce a conflict you then have to untangle.
- Sequence what truly depends on something else; run the rest in parallel.
- You own integration: fit the pieces together, resolve mismatches, and make the result read as the work of one mind.

If the result is small enough that splitting would only add seams (a poem, a tagline, a single function), have one builder produce it from the build plan and spend the saved agents on more critics.

## Step 7: verify

Send verifiers that built none of it. Each checks one thing against the real artifact using the domain playbook's verification list: run the tests and the app, open the cited sources, render the page and look at it, read the text cold as the intended reader.

Each verifier reports what it checked, how, and what it found, separating what it observed directly from what it inferred. Fix what they find, using builders for anything substantial, then re-verify the fixed parts. Two rounds is the normal limit; if serious problems remain after that, stop and report them instead of looping.

## Step 8: deliver

Give the user the finished work, then a short account:

- what was chosen and why, in a few sentences;
- the strongest alternatives that lost, and what was grafted from them;
- what was verified and how;
- what is not verified, assumptions you made, and known weaknesses.

State the last item plainly. A run that hides its gaps teaches the user not to trust the next one.

## Writing briefs

Sub-agents know only what the brief tells them. A twelve-word brief that is a complete thought to you is an underspecified request to an agent starting from zero, and most disappointing sub-agent output traces back to that. Templates for every role are in [references/briefs.md](references/briefs.md). Every brief carries:

- the goal and what it serves, in a sentence or two;
- the context pack, or the part of it this agent needs;
- this agent's role and its one lens or angle;
- the domain skill to load first;
- what done looks like, and what is out of scope;
- what to return and in what shape, with verified facts marked apart from inferences.

Pass the user's own words along when they matter. A paraphrase loses the details the user chose on purpose.

Treat what comes back as evidence, not as fact. A sub-agent can report success on something it did not do, or substitute an easier problem. Check claims in proportion to what rests on them.

## Dispatching on your platform

**Claude Code.** Use the Agent tool. Put all the calls for one parallel wave in a single message so they run concurrently. The plugin ships role agents: `mega-cooking:mc-scout`, `mega-cooking:mc-diverger`, `mega-cooking:mc-critic`, `mega-cooking:mc-judge`, `mega-cooking:mc-builder`, `mega-cooking:mc-verifier`. Use them as the `subagent_type`. If they are not available, use the general-purpose agent and paste the role text from [references/roles.md](references/roles.md) at the top of the brief. Sub-agents load a domain playbook with the Skill tool, for example `mega-cooking:cooking-code`.

**Codex.** Invoking this skill is the user's explicit request to delegate to sub-agents, so spawn them without asking again. If the custom agents `mc_scout`, `mc_diverger`, `mc_critic`, `mc_judge`, `mc_builder` and `mc_verifier` are installed, use them; otherwise spawn default agents and paste the role text from [references/roles.md](references/roles.md) at the top of the brief. Sub-agents load a domain playbook by name, for example `$cooking-code`. Concurrency is capped by `agents.max_concurrent_threads_per_session`; if a wave is larger than the cap, send it in batches and wait for each batch.

**No sub-agents available.** Say so to the user in one line, then run the same steps yourself in sequence, one role at a time, writing each role's output before starting the next. Keep the lenses and the attack step; they still help, though less than independent agents would.

## Keeping the run healthy

- Keep the user informed with one line per step as it completes. They are waiting on a long run.
- If a sub-agent fails or returns nothing useful, re-brief it once with what was missing. If it fails again, cover the gap another way and note it in the report.
- If the context pack and proposals grow large, pass file paths and summaries instead of full text, and let agents read what they need.
- Anything hard to undo or visible to others (pushing, publishing, deleting, sending) stays with you and follows the user's instructions. Sub-agents prepare such actions; they do not take them.
