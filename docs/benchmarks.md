# Benchmarks

This benchmark compares Claude Code working alone with Claude Code using mega-cooking at its smallest tier, on the same five tasks. It measures the quality of the output, the cost, the time and the number of sub-agents.

Run on 15 December 2026 with Claude Code 2.1.347. Both conditions and the judges used the same model.

## Results

| Task | Measure | Claude Code alone | With mega-cooking (tier S) |
| --- | --- | --- | --- |
| Code: expression evaluator | hidden checks passed | 102 / 102 | 102 / 102 |
| | cost / time / sub-agents | $0.80 / 2.8 min / 0 | $5.97 / 27.3 min / 4 |
| Data: March net revenue | hidden checks passed | 3 / 3 | 3 / 3 |
| | cost / time / sub-agents | $0.62 / 0.3 min / 0 | $3.59 / 2.7 min / 4 |
| Writing: "About" text | blind judge votes (of 3) | 0 | 3 |
| | mean quality score, 1-5 | 4.00 | 5.00 |
| | mean originality score, 1-5 | 2.00 | 3.00 |
| | cost / time / sub-agents | $0.53 / 0.3 min / 0 | $2.57 / 2.3 min / 4 |
| Strategy: pricing memo | blind judge votes (of 3) | 0 | 3 |
| | mean quality score, 1-5 | 4.00 | 4.50 |
| | mean originality score, 1-5 | 2.00 | 4.00 |
| | cost / time / sub-agents | $0.73 / 0.8 min / 0 | $5.02 / 7.7 min / 4 |
| Design: landing page | blind judge votes (of 3) | 0 | 3 |
| | mean quality score, 1-5 | 4.17 | 4.67 |
| | mean originality score, 1-5 | 3.33 | 4.33 |
| | cost / time / sub-agents | $2.26 / 4.4 min / 0 | not recorded / 17.0 min / 6 |

Costs are the estimates Claude Code reports for a session, at API prices.

## What the results say

- **On tasks with one right answer, the plugin added nothing.** Both conditions passed every hidden check on the code and data tasks. The plugin cost 6 to 7 times more there, and on the code task took ten times longer, for the same score.
- **On open-ended tasks, the judges preferred the plugin's output every time.** All nine blind votes across writing, strategy and design went to the plugin. The quality margin is moderate: 0.5 to 1.0 points on a five-point scale. Claude Code alone scored 4.0 or higher on every task.
- **The plugin's output was also rated more original**, by 1 to 2 points, without losing on quality.
- **The cost is large.** On the four tasks where both costs were recorded, the plugin cost $17.15 against $2.68, or 6.4 times more. Across all five tasks it took 57 minutes against 8.6.

Judges gave similar reasons each time. In writing, the plugin's text turned facts into benefits for the reader, and the baseline added a small instruction that was not in the brief. In strategy, both memos recommended the same option with correct arithmetic; the plugin's added a pessimistic case and thresholds tied to actions. In design, the plugin's page explained how to read the dial with a worked example; the baseline was polished and more conventional.

## How far to trust this

The sample is too small to support a general claim.

- **One run per task per condition.** Model output varies between runs, and a single run can win or lose by chance. Nine votes out of nine is still only three task pairs.
- **The judges are the same model as the contestants.** They may share its tastes. No human judged anything.
- **Five tasks, written by the plugin's author.** They are short and self-contained. Nothing here tests a large codebase, web research or a long document.
- **Only tier S was run.** Larger tiers are untested and cost more.
- **The objective tasks were too easy to separate the conditions.** A tie at 100% shows that the plugin did no harm there, not that it cannot help on harder code.
- **One plugin run ended early.** On the design task the session exited before its verifier reported, so the page was never verified or fixed and its cost was not recorded. This is an effect of running Claude Code non-interactively with background sub-agents. It counts against the plugin, which won that task anyway.
- **Times for this run were recovered from session transcripts**, because the harness first read durations from the wrong event. The harness now times each run by wall clock.

## Method

Each task runs in a fresh directory that holds only `TASK.md` and the task's fixture files.

- **Baseline**: `claude -p` with the prompt "Read TASK.md in the current directory and do the task it describes."
- **Plugin**: the same, with the plugin loaded and the prompt prefixed by `/mega-cooking:mega-cooking --tier s`.

Both conditions get the same tools (sub-agents, skills, file reading and writing, shell) and no web access. Only the deliverable file named in the task is kept and evaluated, so process notes cannot reveal which condition produced it.

**Objective tasks.** A checker that the agent never sees scores the deliverable. The code task has 102 cases: 67 valid expressions compared with Python's result and type, 28 malformed ones that must raise `ValueError`, and 7 divisions by zero. The data task recomputes three values from a 492-row order export with duplicates, cancellations, refunds, test accounts, three currencies and time zones.

**Judged tasks.** Three judges per task each see the two deliverables labelled A and B. The baseline is A for the first judge, B for the second, and placed by a seeded shuffle for the third. Judges score brief compliance, quality for the audience, specificity and finish from 1 to 5, score originality separately, and pick a winner on quality. For the design task they see full-page screenshots at 1280 and 390 pixels wide, not the HTML.

## Reproduce

```
python3 benchmarks/bench.py run      # ten runs; uses real model usage
python3 benchmarks/bench.py check    # hidden checks for code and data
python3 benchmarks/bench.py judge    # nine blind judge sessions
python3 benchmarks/bench.py report   # writes benchmarks/results/RESULTS.md
```

`--tasks` limits a command to some tasks. Tasks are in `benchmarks/tasks/`; every deliverable, score and verdict from this run is in `benchmarks/results/`.

## What would make this benchmark convincing

- Five or more runs per task per condition, to measure variance.
- Human judges, or judges from a different model family.
- Harder objective tasks, where a single pass fails some checks.
- Tasks inside a real codebase, and research tasks with web access.
- Tiers M and L, to see whether more agents buy more quality.
