#!/usr/bin/env python3
"""Benchmark: Claude Code alone versus Claude Code with mega-cooking.

  bench.py run     run every task under both conditions
  bench.py check   score objective tasks with their hidden checkers
  bench.py judge   blind pairwise judging of the other tasks
  bench.py report  write results/RESULTS.md

Each task runs in a fresh directory holding only TASK.md and the task's
fixtures. Both conditions get the same prompt and tools; the mega condition
loads the plugin and prefixes the prompt with the skill at tier S. Only the
deliverable file is kept and evaluated, so judges cannot tell conditions apart
from process notes.
"""
import argparse
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent / "plugins" / "mega-cooking"
TASKS = HERE / "tasks"
RESULTS = HERE / "results"
CONDITIONS = ("baseline", "mega")
PROMPT = "Read TASK.md in the current directory and do the task it describes."
TOOLS = "Agent,Skill,Read,Grep,Glob,Write,Edit,Bash"
JUDGES = 3
CRITERIA = ["meets_brief", "quality_for_audience", "specific_to_case", "finish", "originality"]


def tasks(selected=None):
    names = sorted(p.name for p in TASKS.iterdir() if (p / "TASK.md").exists())
    return [n for n in names if not selected or n in selected]


def meta(task):
    return json.loads((TASKS / task / "meta.json").read_text())


def claude(prompt, cwd, tools, plugin=False, timeout=2400):
    cmd = ["claude", "-p", "--allowedTools", tools, "--output-format", "stream-json", "--verbose"]
    if plugin:
        cmd += ["--plugin-dir", str(PLUGIN)]
    started = time.time()
    proc = subprocess.run(cmd + [prompt], cwd=cwd, capture_output=True, text=True,
                          stdin=subprocess.DEVNULL, timeout=timeout)
    minutes = round((time.time() - started) / 60, 1)
    # A session with background sub-agents emits several result events; the cost
    # is cumulative, so keep the largest, and time the process by wall clock.
    agents, final, cost = 0, {}, None
    for line in proc.stdout.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "assistant" and not event.get("parent_tool_use_id"):
            agents += sum(1 for c in event["message"]["content"]
                          if c.get("type") == "tool_use" and c.get("name") in ("Agent", "Task"))
        if event.get("type") == "result":
            final = event
            if event.get("total_cost_usd"):
                cost = max(cost or 0, event["total_cost_usd"])
    return {"cost_usd": round(cost, 2) if cost else None, "minutes": minutes,
            "sub_agents": agents, "text": final.get("result") or ""}


def run_one(task, condition, work):
    cwd = work / task / condition
    cwd.mkdir(parents=True)
    shutil.copy(TASKS / task / "TASK.md", cwd)
    fixtures = TASKS / task / "fixtures"
    if fixtures.is_dir():
        shutil.copytree(fixtures, cwd, dirs_exist_ok=True)
    mega = condition == "mega"
    prompt = f"/mega-cooking:mega-cooking --tier s {PROMPT}" if mega else PROMPT
    try:
        metrics = claude(prompt, cwd, TOOLS, plugin=mega)
    except subprocess.TimeoutExpired:
        metrics = {"cost_usd": None, "minutes": None, "sub_agents": None, "text": "timeout"}
    out = RESULTS / task / condition
    out.mkdir(parents=True, exist_ok=True)
    deliverable = cwd / meta(task)["deliverable"]
    metrics["delivered"] = deliverable.exists()
    if deliverable.exists():
        shutil.copy(deliverable, out)
    metrics.pop("text")
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(f"done {task}/{condition}: {metrics}", flush=True)


def cmd_run(args):
    work = Path(tempfile.mkdtemp(prefix="mega-bench-", dir=args.work))
    jobs = [(t, c, work) for t in tasks(args.tasks) for c in CONDITIONS if not args.conditions or c in args.conditions]
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(lambda j: run_one(*j), jobs))


def cmd_check(args):
    for task in tasks(args.tasks):
        if meta(task)["kind"] != "objective":
            continue
        for condition in CONDITIONS:
            out = RESULTS / task / condition
            proc = subprocess.run([sys.executable, str(TASKS / task / "check.py"), str(out)],
                                  capture_output=True, text=True, timeout=120)
            try:
                score = json.loads(proc.stdout)
            except json.JSONDecodeError:
                score = {"passed": 0, "total": None, "failures": [proc.stderr[-300:]]}
            (out / "score.json").write_text(json.dumps(score, indent=2) + "\n")
            print(task, condition, score["passed"], "/", score["total"])


JUDGE_PROMPT = """You are judging two anonymous submissions, A and B, for the same task.

Read TASK.md, then the submissions: {files}.

Score each submission from 1 to 5 on:
- meets_brief: every stated requirement and constraint is met, and no facts are invented
- quality_for_audience: how well it would work for the people it is for
- specific_to_case: it is about this case, not generic material
- finish: polish and absence of errors
- originality: how far it departs from the expected approach (reported separately)

Then pick the winner on overall quality. Originality counts only to separate
submissions that are otherwise equal. Say "tie" only if you cannot separate them.

Reply with one JSON object and nothing else:
{{"A": {{"meets_brief": 0, "quality_for_audience": 0, "specific_to_case": 0, "finish": 0, "originality": 0}},
 "B": {{...same keys...}}, "winner": "A" | "B" | "tie", "reason": "one or two sentences"}}"""


def judge_one(task, index, work):
    kind, name = meta(task)["kind"], meta(task)["deliverable"]
    rng = random.Random(f"{task}-{index}")
    order = list(CONDITIONS)
    if index % 2 == 1:
        order.reverse()
    if index >= 2:
        rng.shuffle(order)
    labels = dict(zip("AB", order))
    cwd = work / task / f"judge{index}"
    cwd.mkdir(parents=True)
    shutil.copy(TASKS / task / "TASK.md", cwd)
    files = []
    for label, condition in labels.items():
        src = RESULTS / task / condition / name
        if kind == "rendered":
            subprocess.run(["node", str(HERE / "render.js"), str(src), str(cwd / label)], check=True, timeout=120)
            files += [f"{label}-1280.png", f"{label}-390.png"]
        else:
            shutil.copy(src, cwd / f"{label}{src.suffix}")
            files.append(f"{label}{src.suffix}")
    reply = claude(JUDGE_PROMPT.format(files=", ".join(files)), cwd, "Read", timeout=900)["text"]
    match = re.search(r"\{.*\}", reply, re.S)
    verdict = json.loads(match.group(0)) if match else {"winner": "invalid", "reason": reply[:200]}
    verdict["labels"] = labels
    verdict["winner_condition"] = labels.get(verdict.get("winner"), verdict.get("winner"))
    print(f"judged {task} #{index}: {verdict['winner_condition']}", flush=True)
    return verdict


def cmd_judge(args):
    work = Path(tempfile.mkdtemp(prefix="mega-judge-", dir=args.work))
    for task in tasks(args.tasks):
        if meta(task)["kind"] == "objective":
            continue
        name = meta(task)["deliverable"]
        if not all((RESULTS / task / c / name).exists() for c in CONDITIONS):
            print(f"skip {task}: a deliverable is missing")
            continue
        with ThreadPoolExecutor(JUDGES) as pool:
            verdicts = list(pool.map(lambda i: judge_one(task, i, work), range(JUDGES)))
        (RESULTS / task / "judgments.json").write_text(json.dumps(verdicts, indent=2) + "\n")


def cmd_report(args):
    lines = ["# Benchmark results", "", "Generated by `benchmarks/bench.py report`. Method and reading notes: `docs/benchmarks.md`.", "",
             "| Task | Measure | Claude Code alone | With mega-cooking (tier S) |", "| --- | --- | --- | --- |"]
    cost = {c: 0.0 for c in CONDITIONS}
    mins = {c: 0.0 for c in CONDITIONS}
    missing = False
    for task in tasks():
        m = {c: json.loads((RESULTS / task / c / "metrics.json").read_text()) for c in CONDITIONS}
        for c in CONDITIONS:
            cost[c] += m[c]["cost_usd"] or 0
            mins[c] += m[c]["minutes"] or 0
        if meta(task)["kind"] == "objective":
            s = {c: json.loads((RESULTS / task / c / "score.json").read_text()) for c in CONDITIONS}
            lines.append(f"| `{task}` | hidden checks passed | {s['baseline']['passed']} / {s['baseline']['total']} | {s['mega']['passed']} / {s['mega']['total']} |")
        else:
            verdicts = json.loads((RESULTS / task / "judgments.json").read_text())
            wins = {c: sum(v["winner_condition"] == c for v in verdicts) for c in CONDITIONS}
            ties = len(verdicts) - sum(wins.values())
            lines.append(f"| `{task}` | blind judge votes ({len(verdicts)}{', ' + str(ties) + ' tie' if ties else ''}) | {wins['baseline']} | {wins['mega']} |")
            for crit, label in (("quality", "mean quality score, 1-5"), ("originality", "mean originality score, 1-5")):
                keys = [k for k in CRITERIA if k != "originality"] if crit == "quality" else ["originality"]
                avg = {}
                for c in CONDITIONS:
                    vals = [v[lab][k] for v in verdicts for lab, cond in v["labels"].items() if cond == c and lab in v for k in keys]
                    avg[c] = sum(vals) / len(vals) if vals else float("nan")
                lines.append(f"| | {label} | {avg['baseline']:.2f} | {avg['mega']:.2f} |")
        cell = lambda x: f"{'$%.2f' % x['cost_usd'] if x['cost_usd'] else 'not recorded'} / {x['minutes']} min / {x['sub_agents']}"
        lines.append(f"| | cost / time / sub-agents | {cell(m['baseline'])} | {cell(m['mega'])} |")
        missing = missing or any(m[c]["cost_usd"] is None for c in CONDITIONS)
    lines.append(f"| **Total** | cost / time | ${cost['baseline']:.2f} / {mins['baseline']:.1f} min | ${cost['mega']:.2f} / {mins['mega']:.1f} min |")
    if missing:
        lines += ["", "Totals leave out the cost of any run marked \"not recorded\"."]
    (RESULTS / "RESULTS.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["run", "check", "judge", "report"])
    parser.add_argument("--tasks", nargs="*", help="limit to these task ids")
    parser.add_argument("--conditions", nargs="*", choices=CONDITIONS)
    parser.add_argument("--jobs", type=int, default=3, help="parallel runs")
    parser.add_argument("--work", default=None, help="parent directory for scratch work dirs")
    args = parser.parse_args()
    {"run": cmd_run, "check": cmd_check, "judge": cmd_judge, "report": cmd_report}[args.command](args)


if __name__ == "__main__":
    main()
