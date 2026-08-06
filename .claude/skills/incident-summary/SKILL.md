---
name: incident-summary
description: Investigate a ServiceNow-style incident ticket (login failures, app-reset loops, etc.) by running a root-cause checklist against it and comparing it to similar resolved past incidents. Use when asked to triage, summarize, or find the root cause of an incident by ID. Read-only — never modifies any file.
argument-hint: "<incident ID, e.g. INC0012345>"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob
---

# Incident Summary

Investigate the incident identified by `$ARGUMENTS` as a senior on-call
engineer would: work a checklist, compare against how similar past incidents
were actually resolved, and state a root cause with justification. This
Skill is strictly read-only — never edit, create, or delete any file,
including `sample_data/incidents.json`.

## Argument handling

`$ARGUMENTS` must be a single incident ID (e.g. `INC0012345`).

If `$ARGUMENTS` is empty or does not match any `incident_id` in
`sample_data/incidents.json`, do not proceed. Instead output the list of
known incident IDs (with their `status` and `category`) and an invocation
example, e.g. `/incident-summary INC0012345`.

## Procedure

1. Read `sample_data/incidents.json` and find the record whose
   `incident_id` matches `$ARGUMENTS`. This is the **target incident**.
2. Read `references/checklists.md`.
3. Select the checklist section matching the target incident's `category`
   (`login-failure`, `app-reset-loop`, or `general` as fallback).
4. Work through every item in the selected checklist against the target
   incident's fields (`description`, `affected_system`, `reported_at`,
   `resolution_notes`, and — if already resolved — `root_cause` /
   `resolution`). For each item, assign one status:
   - **Confirmed** — the ticket's own text supports this as a factor.
   - **Ruled out** — the ticket's own text contradicts this as a factor.
   - **Insufficient data** — the ticket does not say either way.
   Do not fabricate log lines, metrics, or system state that are not in the
   record. "Insufficient data" is a valid and expected outcome for several
   items — do not force a Confirmed/Ruled out verdict to fill the table.
5. Search `sample_data/incidents.json` for other records with
   `status: "resolved"` that share the same `category` as the target
   incident (and, secondarily, the same `affected_system` or overlapping
   keywords in `title`/`description`). These are the **similar past
   incidents**.
6. If the target incident is itself already `resolved`, still run the
   checklist and similar-incident search — treat its own `root_cause` and
   `resolution` as the answer key to check your analysis against, and say
   so explicitly in the output.
7. Synthesize a root cause hypothesis by combining the Confirmed checklist
   items with the root causes of the similar past incidents found in step
   5. Justify the hypothesis by naming exactly which checklist items and
   which past `incident_id`(s) support it.
8. If the Confirmed checklist items and past incidents point in different
   directions, or there are too many "Insufficient data" items to
   distinguish between plausible causes, say so plainly and list what
   information (which logs, metrics, or checks) would be needed to
   disambiguate — do not guess a single root cause to force a clean answer.

## Output

### Incident summary
ID, title, category, affected system, scope/impact, and current status
(open/resolved), in a few sentences.

### Checklist results
A table: checklist item | status (Confirmed / Ruled out / Insufficient data)
| evidence or reasoning from the ticket text.

### Similar past incidents
For each match: `incident_id`, title, root cause, and resolution. If none
are found, say so explicitly rather than stretching a weak match.

### Root cause analysis
The most likely root cause, or an explicit statement that evidence is
insufficient to pick one.

### Justification
Which Confirmed checklist items and which past incident(s) the conclusion
rests on. If the target incident was already resolved, note whether this
analysis matches its recorded `root_cause`.