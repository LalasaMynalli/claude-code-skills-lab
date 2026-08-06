---
name: delivery-metrics
description: Calculates and explains pull-request delivery metrics from
the project's sample JSON data. Use when asked to calculate review
turnaround, defect escape rate, or summarize delivery performance.
argument-hint: "<review-turnaround|defect-escape-rate|all>"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(python *)
---

# Delivery Metrics

Calculate delivery metrics from `sample_data/pull_requests.json` using the
existing functions in `app/metrics.py`. Never reimplement a metric formula
inside this Skill — always call the application function. Never edit
application code, tests, or sample data.

## Argument handling

`$ARGUMENTS` must be one of: `review-turnaround`, `defect-escape-rate`, `all`.

If `$ARGUMENTS` is empty or not one of these values, do not calculate
anything. Instead output:

- The list of valid arguments: `review-turnaround`, `defect-escape-rate`, `all`
- Invocation examples:
  - `/delivery-metrics review-turnaround`
  - `/delivery-metrics defect-escape-rate`
  - `/delivery-metrics all`

## Procedure

1. Read `sample_data/pull_requests.json` to confirm it exists and inspect
   its record shape.
2. Determine which metric(s) to run from `$ARGUMENTS`:
   - `review-turnaround` → run only the review-turnaround calculation.
   - `defect-escape-rate` → run only the defect-escape-rate calculation.
   - `all` → run both.
3. For each selected metric, calculate it by running a Python command
   (`Bash(python *)`) that imports the relevant function from
   `app.metrics` and applies it to every record in
   `sample_data/pull_requests.json`. Do not hand-compute values — the
   reported numbers must come from actual command output.

   **review-turnaround**
   - For each PR, read `created_at` and `first_review_at`.
   - Call `app.metrics.review_turnaround_hours(pr_created, first_review)`
     per PR.
   - Compute the average of the per-PR results.

   **defect-escape-rate**
   - For each PR, read `production_defects` and `total_defects`.
   - Call `app.metrics.defect_escape_rate(production_defects, total_defects)`
     per PR.
   - Also call `app.metrics.defect_escape_rate` once more on the summed
     `production_defects` and summed `total_defects` across all PRs, to get
     the aggregate rate (not an average of per-PR rates).
4. If a Python command fails or a required field is missing from a record,
   report that plainly — do not substitute an invented number and do not
   claim the calculation succeeded.
5. Note any records that are missing required fields, or any values that
   look inconsistent (e.g. negative counts, `first_review_at` earlier than
   `created_at`), under "Data-quality observations."

## Output

Produce one block per calculated metric, using this structure:

### Metric
### Definition
### Formula
### Required source fields
### PR-level results
### Aggregate result
### Interpretation
### Data-quality observations

For `review-turnaround`:
- **Formula**: elapsed hours between `created_at` and `first_review_at`
  (via `review_turnaround_hours`), averaged across PRs.
- **Required source fields**: `created_at`, `first_review_at`.
- **PR-level results**: turnaround hours per PR (`pr_id` → hours).
- **Aggregate result**: the average turnaround across all PRs.
- **Interpretation**: explain that this measures how long a PR waited for
  its first submitted review — a proxy for review responsiveness, not
  review thoroughness.

For `defect-escape-rate`:
- **Formula**: `production_defects / total_defects * 100` (via
  `defect_escape_rate`), both per PR and in aggregate.
- **Required source fields**: `production_defects`, `total_defects`.
- **PR-level results**: escape rate per PR (`pr_id` → percent).
- **Aggregate result**: the escape rate computed from summed
  `production_defects` and summed `total_defects` across all PRs — not an
  average of the per-PR percentages.
- **Interpretation**: explain that this measures the share of all
  discovered defects that reached production rather than being caught
  earlier — a proxy for defect-containment effectiveness.

For `all`, produce both blocks in the order above.

Never invent PR data, field values, or results. Every number shown must be
traceable to the output of a command actually run in this session.
