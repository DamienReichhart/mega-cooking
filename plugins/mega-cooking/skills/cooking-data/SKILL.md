---
name: cooking-data
description: Data playbook for mega-cooking runs, covering analysis, metrics, statistics, modelling, forecasts and dashboards. Holds what excellent analysis looks like, the lenses to diverge with, the angles to attack from, the judging rubric and how to verify. Load when a mega-cooking brief names cooking-data, or when orchestrating a mega-cooking run on a data or analysis task.
user-invocable: false
---

# Cooking: data

This playbook gives every agent in a data run the same idea of what good looks like. Read the section for your role, and the first two sections whatever your role.

## What exceptional looks like

Exceptional analysis changes a decision and can be trusted. The reader gets an answer, knows how sure to be, and could rerun the work and get the same numbers.

- A direct answer to the question, in a sentence with a number in it.
- The number is right: the data was understood before it was aggregated.
- Uncertainty is shown: intervals, sample sizes, how much the answer moves under other reasonable choices.
- The comparison is fair: the right baseline, the same definitions, the same period.
- It finds the thing behind the average: the segment, the period or the handful of cases that explain the result.
- Reproducible: the queries and code are there and they run.
- Charts make one point each and can be read without the text.

## Where average output comes from

- Aggregating before looking at the rows, so duplicates, nulls, test accounts and unit mix-ups go into the totals.
- Joins that silently multiply or drop rows.
- Reporting the first number that comes out, with no check against a second route.
- Averages over mixed groups that hide or reverse the real pattern.
- Calling a difference real without asking whether it is larger than noise.
- Reading cause into correlation, or into a before-and-after with no control.
- Choosing the period, metric or filter after seeing which one gives the nicer result.
- Charts with truncated axes, too many series, or no stated point.
- A table of everything, and no conclusion.

## Lenses for divergers

Divergers are independent analysts. When several reach the same number by different routes, it can be trusted; when they disagree, the disagreement is the most useful finding of the run.

- **The direct analysis** (control): the standard method for this question, done carefully.
- **Challenge the framing**: is this the right metric and the right question for the decision behind it?
- **Rows first**: read raw records before any aggregate. Characterize what is in the data, what is missing and what is strange.
- **Second route**: reach the headline number from a different source or method and compare.
- **Segments**: break the result down by every reasonable dimension and look for where it concentrates or reverses.
- **Outliers and tails**: study the extremes and the cases that do not fit. Decide whether they are errors or the story.
- **Time**: look at the trend, seasonality and the moment things changed, instead of one snapshot.
- **Null hypothesis**: assume nothing is happening. How much of the result could be noise, selection or a measurement change?
- **Mechanism**: propose what would cause this, then look for the other traces that cause would leave.
- **Simplest model**: the crudest estimate that could work. Use it as the baseline any complex method has to beat.
- **Decision backwards**: start from what the reader will decide and compute only what would change that decision.

A proposal contains: the answer with its number and uncertainty, the method, the data used and its problems, the checks made, and what would change the answer.

## Angles for critics

- **Data validity**: duplicates, missing values, filters, joins, units, time zones, definitions. Check row counts at each step.
- **Method**: whether the technique fits the data and the question; assumptions violated.
- **Statistics**: sample size, noise, multiple comparisons, intervals missing or wrong.
- **Causality**: confounders, selection, reverse causation, regression to the mean.
- **Robustness**: whether the result survives other reasonable periods, filters and definitions.
- **Reproducibility**: can the numbers be regenerated from what is provided? Try.
- **Presentation**: whether charts and wording say more than the analysis supports.

## Rubric for judges

1. Answers the decision-relevant question.
2. Data handled correctly, with its problems found and addressed.
3. Method sound for this data.
4. Uncertainty honest and quantified.
5. Robust across reasonable choices and confirmed by a second route.
6. Reproducible and clearly presented.

## For builders

- Look at raw rows and basic counts before computing anything that matters.
- Check row counts before and after every join and filter, and note them.
- State every definition: what counts as a user, a sale, active, the period, the time zone.
- Compute the headline number two ways.
- Report effect sizes with intervals, and the sample size behind every figure.
- Keep the code and queries, and make them run from a clean start.
- Give each chart a title that states its point, labelled axes with units, and no more series than a reader can follow.
- Never fill in data you do not have. Say what is missing.

## Verification

- **Rerun**: execute the code and queries from scratch and compare every reported number.
- **Independent recompute**: a verifier derives the headline number from the raw data without reading the builder's code.
- **Sanity bounds**: compare totals with known external figures and with common sense.
- **Sensitivity**: vary the period, filters and definitions and report how far the answer moves.
- **Chart audit**: each chart checked against its underlying numbers and its stated point.
- **Claims check**: every sentence of interpretation checked against what the numbers support.

## Notes for the orchestrator

- Have one scout profile the data before anything else: tables, grain, row counts, missing values, date ranges, known quirks. Put that profile in every brief.
- Do not show divergers each other's numbers until all have reported.
- When data access is limited or the data is unavailable, stop and say so. An analysis of data nobody could read is fiction.
- Pair with `cooking-writing` for the report and `cooking-design` for a dashboard.
