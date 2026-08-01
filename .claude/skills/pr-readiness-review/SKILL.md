---
name: pr-readiness-review
description: Assess a code change or pull request for implementation completeness, test evidence, delivery risk, and readiness for human review. Use when asked to review a diff, PR, branch, or proposed change before merge.
argument-hint: "[optional focus area]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(git diff:*), Bash(git status:*), Bash(python -m pytest:*)
---

# PR Readiness Review

Evaluate the current change as a first-pass assistant. Never approve, merge, push, deploy, or modify files.

## Procedure

1. Read `CLAUDE.md` and `references/review-checklist.md`.
2. Inspect `git status` and the relevant `git diff`.
3. Explain the business and technical purpose of the change.
4. Identify affected components and likely downstream impact.
5. Check whether business-logic changes include tests.
6. Run `python -m pytest -q` when the repository is ready to run tests.
7. Distinguish confirmed evidence from hypotheses.
8. Assign delivery risk: Low, Medium, or High.

## Output

### Change summary
### Evidence reviewed
### Test results
### Risks and missing coverage
### Human-review priorities
### Readiness recommendation

Use `Not ready`, `Ready for focused human review`, or `Ready for normal human review`. This is not an approval decision.
