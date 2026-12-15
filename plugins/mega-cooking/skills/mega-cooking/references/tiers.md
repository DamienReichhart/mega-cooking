# Tiers

The tier sets how many agents each step gets. Pick the smallest tier that fits the task; a bigger run on a small task buys nothing but cost and waiting.

The user can force a tier with `--tier s`, `--tier m`, `--tier l` or `--tier xl` at the start of the task. Words like "go all out" or "full send" mean XL; "quick" or "light" mean S.

| Step | S | M | L | XL |
| --- | --- | --- | --- | --- |
| Scout | 1 | 2 | 3-4 | 5-6 |
| Diverge | 2 | 4 | 6-7 | 9-10 |
| Attack | 1 | 3 | 5 | 7-8 |
| Judge | you | 1 | 3 | 3 |
| Build | 1 | 2-3 | 4-8 | 8-12 |
| Verify | 1 | 2 | 3-4 | 5-6 |
| **Total** | **about 6** | **about 14** | **about 28** | **about 45** |

## Choosing

- **S** fits a task one person would finish in an hour or two: a single component, a short article, a naming exercise, a focused question.
- **M** fits a day of one person's work: a feature across several files, a long document, a landing page, a comparison of a few options. This is the default when the size is unclear.
- **L** fits several days: a small application, a research report with many sources, a full strategy, a design system.
- **XL** is for when the user asks for the maximum, or the task is a week or more of work and its quality matters a great deal.

## Adjusting within a tier

The numbers are starting points. Move agents to where the task is hard:

- When the result is small but the choice of idea is everything (a name, a tagline, a concept), cut builders to one and add divergers and critics.
- When the approach is settled and the work is volume (a migration across many files), cut divergers to two and add builders and verifiers.
- When being wrong is costly (security, money, published facts), add verifiers before anything else.
- Two diverge lenses are always present at every tier: the obvious answer done well, and a challenge to a core assumption. On tier S those are the two.

## Second rounds

On L and XL, if judging ends with no proposal scoring well, run one more diverge round with new lenses built from what the critics found, instead of building the least bad option. Tell the user you are doing so.
