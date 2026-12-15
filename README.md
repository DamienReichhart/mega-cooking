# Mega Cooking

A plugin for Claude Code and Codex that turns a big task into a multi-agent run. The main agent becomes an orchestrator: it sends sub-agents to explore competing approaches, has other sub-agents attack them, has independent judges pick, builds the winner in parallel, and has the result checked by agents that did not build it.

## Why it is built this way

Asking an agent to "use lots of sub-agents and make it amazing" does not work. Ten agents with the same brief return the same average answer ten times. The plugin relies on three mechanisms instead:

- **Forced difference.** Every exploring agent gets a different lens (for code: data model first, smallest interface, failure first, and so on). One always does the obvious answer well, as a control. One always challenges the task's framing.
- **Independent attack.** Critics and judges never review their own work, and each critic has one angle. One critic on every run looks only for generic content and filler.
- **Evidence before the claim.** Verifiers check the real artifact: they run the tests, open the sources, render the page.

Quality outranks originality throughout. Judges score on the criteria, the conventional answer wins when it is better, and originality only breaks ties.

Sub-agents receive domain context through playbook skills, so a coding agent gets coding standards and a writing agent gets writing standards.

## Install

### Claude Code

```
/plugin install mega-cooking --marketplace DamienReichhart/mega-cooking
```

On versions before 2.1.275, use two steps:

```
/plugin marketplace add DamienReichhart/mega-cooking
/plugin install mega-cooking@mega-cooking
```

### Codex

```
codex plugin marketplace add DamienReichhart/mega-cooking
codex plugin add mega-cooking@mega-cooking
```

Start a new Codex session afterwards.

Codex plugins cannot ship custom agents. The skill works without them by pasting each role's instructions into the brief. To install the role agents as real Codex agents, copy them from the installed plugin:

```
mkdir -p ~/.codex/agents
cp ~/.codex/plugins/cache/mega-cooking/mega-cooking/*/codex-agents/mc_*.toml ~/.codex/agents/
```

From a clone of this repository, `scripts/install-codex-agents.sh` does the same, and `--project` installs into the current project's `.codex/agents` instead.

Large runs send many agents at once. If Codex queues them, raise the cap in `~/.codex/config.toml`:

```toml
[agents]
max_concurrent_threads_per_session = 12
```

## Use

Explicitly:

```
/mega-cooking Build a CLI that turns a folder of Markdown notes into a searchable static site
/mega-cooking --tier xl Write the launch essay for our open-source database
```

In Codex, write `$mega-cooking` followed by the task.

The agent also loads the skill on its own when you hand it a large, open-ended or high-stakes task, or ask for the best possible result. It does not trigger on quick questions or small edits.

### Tiers

The orchestrator sizes the run to the task. Force a size with `--tier`.

| Tier | Agents | Fits |
| --- | --- | --- |
| `s` | about 6 | an hour or two of work: one component, a short article, a name |
| `m` | about 14 | a day of work: a feature, a long document, a landing page (default) |
| `l` | about 28 | several days: a small app, a research report, a full strategy |
| `xl` | about 45 | maximum effort on work whose quality matters a great deal |

A run costs roughly 10 to 30 times the tokens of a normal answer and takes much longer. Use it where that buys something. As a reference point, a tier `s` test in Claude Code (a four-line poem, seven agents) cost about $4.

## Recommended companions

A mega-cooking run spends many tokens and many shell calls. The author recommends using it together with three tools that cut that cost. They are separate projects and are not installed by this plugin.

| Tool | What it does | Why it helps here |
| --- | --- | --- |
| [RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk) | A command-line proxy that condenses shell output before the agent reads it. | Every sub-agent that runs tests, builds or searches reads less noise. |
| [fastsh](https://github.com/QwinkleTee/fastsh) | A persistent shell for AI agents on Windows, run as an MCP server in place of PowerShell. | Removes shell start-up time from each of the many commands a run issues. Windows only. |
| [caveman](https://github.com/JuliusBrussee/caveman) | A skill that makes the agent reply in very short prose. | Shortens the status updates and reports that pile up across a run. |

The savings each project advertises are its own figures. None of the three was part of the benchmark below.

## Benchmarks

Five tasks, each done once by Claude Code alone and once with mega-cooking at tier S. Code and data were scored by hidden checks; writing, strategy and design by three blind judges each.

| Task | Claude Code alone | With mega-cooking (tier S) |
| --- | --- | --- |
| Code (102 hidden checks) | 102 passed, $0.80 | 102 passed, $5.97 |
| Data (3 hidden checks) | 3 passed, $0.62 | 3 passed, $3.59 |
| Writing (3 blind judges) | 0 votes, quality 4.00 / 5, $0.53 | 3 votes, quality 5.00 / 5, $2.57 |
| Strategy (3 blind judges) | 0 votes, quality 4.00 / 5, $0.73 | 3 votes, quality 4.50 / 5, $5.02 |
| Design (3 blind judges) | 0 votes, quality 4.17 / 5, $2.26 | 3 votes, quality 4.67 / 5, cost not recorded |

- On tasks with one right answer, the plugin tied and cost 6 to 7 times more.
- On open-ended tasks, judges preferred the plugin's output in all nine votes, by 0.5 to 1.0 points out of five.
- The plugin cost 6.4 times more where both costs were recorded, and took 57 minutes against 8.6 in total.

This is one run per task, judged by the same model that produced the work, so treat it as a first indication. Method, limits and how to reproduce: [docs/benchmarks.md](docs/benchmarks.md).

## The pipeline

| Step | Who | What happens |
| --- | --- | --- |
| 0. Gate | orchestrator | Decides whether the task is worth a run. |
| 1. Frame | orchestrator | Writes the goal, the success criteria, the obvious answer to beat, the constraints, the domains and the tier. |
| 2. Scout | scouts | Gather code, sources, conventions and constraints into a context pack. |
| 3. Diverge | divergers | One committed proposal each, through different lenses, without seeing each other. |
| 4. Attack | critics | One angle each; report the most serious problems they can substantiate. |
| 5. Judge | judges | Score against the rubric, pick a winner, name ideas to graft from the losers. |
| 6. Build | builders | Build non-overlapping units in parallel; the orchestrator integrates. |
| 7. Verify | verifiers | Check the real artifact; fixes are re-verified. |
| 8. Deliver | orchestrator | The result, why it won, what was verified, and what was not. |

## What is in the plugin

| Skill | Purpose |
| --- | --- |
| `mega-cooking` | The orchestrator: pipeline, tiers, brief templates, role prompts. |
| `cooking-code` | Software playbook. |
| `cooking-writing` | Prose, documentation, copy, fiction and naming playbook. |
| `cooking-design` | Interface, brand and layout playbook. |
| `cooking-research` | Investigation and due-diligence playbook. |
| `cooking-strategy` | Product, business and planning playbook. |
| `cooking-data` | Analysis, statistics and modelling playbook. |

Each playbook has the same parts: what exceptional looks like, where average output comes from, lenses for divergers, angles for critics, a rubric for judges, guidance for builders, and a verification list.

Role agents: `mc-scout`, `mc-diverger`, `mc-critic`, `mc-judge`, `mc-builder`, `mc-verifier`. Scouts, critics and judges cannot edit files. No role agent can spawn further agents, which keeps a run from growing without limit.

## Repository layout

```
.claude-plugin/marketplace.json     Claude Code marketplace
.agents/plugins/marketplace.json    Codex marketplace
plugins/mega-cooking/
  .claude-plugin/plugin.json        the manifest, read by both Claude Code and Codex
  skills/                           the orchestrator and six playbooks
  agents/                           Claude Code role agents (generated)
  codex-agents/                     Codex role agents (generated)
roles/                              source of the role prompts
scripts/                            generator, validator, Codex agent installer
benchmarks/                         benchmark harness, tasks and raw results
docs/benchmarks.md                  benchmark method and results
```

## Develop

The role prompts in `roles/` are the single source for the Claude Code agents, the Codex agents and the fallback reference. After editing one:

```
python3 scripts/build_agents.py
python3 scripts/validate.py
claude plugin validate ./plugins/mega-cooking
```

To try local changes in Claude Code without installing:

```
claude --plugin-dir ./plugins/mega-cooking
```

When releasing, bump `version` in `plugins/mega-cooking/.claude-plugin/plugin.json`. It is the only manifest; Codex reads it too.

## Limits

- In the benchmark the plugin gave no gain on well-specified code and data tasks. Use it for open-ended work.
- In non-interactive mode (`claude -p`), a session can exit before its last background sub-agent reports, which skips verification. This happened once in the benchmark.
- More agents means more cost and time. The gate and the tiers exist to keep that proportionate, and they depend on the orchestrator's judgment.
- Sub-agents can report success they did not achieve. The verify step reduces this and does not remove it. Read the "not verified" part of the final report.
- In Codex, adding the marketplace and installing the plugin are tested (Codex CLI 0.177.4). A full run of the pipeline in Codex has not been tested; the skill text follows the public Codex skill and sub-agent documentation.

## License

MIT
