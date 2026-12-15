---
name: cooking-code
description: Software playbook for mega-cooking runs. Holds what excellent code looks like, the lenses to diverge with, the angles to attack from, the judging rubric and how to verify. Load when a mega-cooking brief names cooking-code, or when orchestrating a mega-cooking run on a software task.
user-invocable: false
---

# Cooking: code

This playbook gives every agent in a software run the same idea of what good looks like. Read the section for your role, and the first two sections whatever your role.

## What exceptional looks like

Exceptional software is usually a better idea carried out in unremarkable code. The originality belongs in the design: a data model that makes the hard cases disappear, an interface small enough that it cannot be misused, a decomposition where each part can be understood alone. The code that implements it should be the code a maintainer of this repository would expect to find.

- It solves the problem the user has, including the cases they did not list but will hit in the first week.
- It fits the codebase: same conventions, same libraries, same error handling, same test style. A reader cannot tell where the new code begins.
- Its hard parts are few and concentrated, behind interfaces that hide them.
- It is proven to work by something that ran, and the proof is repeatable.
- It is as small as the problem allows. Every abstraction is earning its place today.

## Where average output comes from

- Building the first design that comes to mind, which is the most common design, not the best one for this problem.
- Writing code before reading the code around it, then reimplementing a helper that exists or breaking a convention.
- Handling the happy path and leaving errors, empty states, concurrency and large inputs to chance.
- Adding layers, options and configuration for needs nobody has stated.
- Reporting success from the code looking right. Code that has not run is a draft.
- Tests that restate the implementation and would pass whether or not the behaviour is correct.

## Lenses for divergers

Each diverger takes one. The orchestrator picks those that fit the task.

- **The obvious design, done well** (control): the standard approach for this stack, with every detail right.
- **Challenge the framing**: assume the task as stated is a symptom. What change one level up would make it unnecessary or trivial?
- **Data model first**: choose the data structures and schema so that the logic becomes simple. Start from what is stored and derive everything else.
- **Smallest interface**: design from the caller's side. What is the least a caller needs to know, and what can become impossible to get wrong?
- **Delete instead of add**: reach the goal mainly by removing or unifying existing code.
- **Failure first**: design around what happens when things go wrong: partial failure, retries, bad input, a crash mid-operation. Derive the happy path from that.
- **Performance budget**: assume ten or a hundred times the expected load or data size and design what still works.
- **Operator's view**: design for the person running and debugging it at 3 a.m.: observability, rollout, rollback, migration.
- **Borrowed architecture**: take the approach a different kind of system uses for the same shape of problem (a database's log, a compiler's passes, a game's update loop) and apply it here.
- **Incremental path**: design so that it ships in small, independently useful steps, each safe to release.

A proposal contains: the approach in a paragraph, the key types and function signatures, the file layout, how it is tested, what it does on failure, and what it costs to change later.

## Angles for critics

- **Correctness**: inputs and states for which this produces a wrong result. Give the concrete case.
- **Edge and failure cases**: empty, huge, concurrent, duplicated, out of order, interrupted halfway.
- **Security**: untrusted input, authorization on every path, secrets, injection, what an attacker controls.
- **Fit with the codebase**: conventions broken, existing code duplicated, dependencies added without need. Check by reading the repository.
- **Complexity**: what could be removed with nothing lost; abstractions with one user; configuration nobody asked for.
- **Change cost**: what happens when the likely next requirement arrives.
- **Testability**: whether the important behaviour can be tested at all, and whether the proposed tests would catch a real bug.
- **Performance**: the hot path, the query count, the memory growth, with numbers where possible.

## Rubric for judges

Score one to five on each, alongside the criteria in the brief.

1. Solves the actual problem, including unstated but predictable cases.
2. Correct under failure and at the edges.
3. Simple: few concepts, small interfaces, nothing speculative.
4. Fits the existing codebase.
5. Verifiable: clear how it is proven to work.
6. Cheap to change when the next requirement comes.

## For builders

- Read the neighbouring code before writing. Match its naming, structure, error handling and tests.
- Search for an existing helper before writing one.
- Write the tests that would fail if the behaviour were wrong, including at least one failure case, and run them.
- Run the code path you changed. If it has a user interface, open it.
- Keep the diff to your unit. Formatting or renaming outside it hides the real change from reviewers.
- Leave no stubs, TODOs standing in for work, or commented-out code.
- Write comments for what the code cannot say: why this approach, what constraint forces it.

## Verification

Each verifier takes one.

- **Tests**: run the full suite, not only the new tests. Report the command and the counts.
- **Build and static checks**: compile, type-check, lint with the project's own configuration.
- **Run it**: start the program and exercise the feature end to end as a user would, including an error path.
- **Adversarial input**: try to break it with the cases from the critic angles.
- **Diff review**: read the whole diff cold for bugs, leftovers and unrelated changes.
- **Regression**: confirm the behaviour next to the change still works.
- **Claims check**: every statement in the builders' reports ("tests pass", "handles X") checked against the artifact.

## Notes for the orchestrator

- Split builders by file ownership. Agree shared types and signatures in the build plan before any builder starts.
- When builders must work in the same repository at once, give each an isolated working copy if your platform offers one, and integrate afterwards.
- Run the full test suite yourself after integration; units that pass alone can fail together.
- For a bug hunt, turn the lenses into competing hypotheses about the cause, one per diverger, and have critics try to refute each with evidence from the running system.
