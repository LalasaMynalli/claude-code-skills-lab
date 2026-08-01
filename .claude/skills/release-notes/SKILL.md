---
name: release-notes
description: Generate concise release notes from Git history and changed files for a specified comparison range. Use when asked to draft release notes or summarize changes between tags, branches, or commits.
argument-hint: "<git range, for example v1.0.0..HEAD>"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(git log:*), Bash(git diff:*)
---

# Release Notes

Generate release notes for `$ARGUMENTS`.

1. Read `CLAUDE.md` and `templates/release-template.md`.
2. Inspect commits and changed files in the requested range.
3. Group user-visible changes, fixes, technical changes, and known risks.
4. Do not invent ticket numbers, test results, or deployment status.
5. Clearly mark missing information.

Return only the completed template.
