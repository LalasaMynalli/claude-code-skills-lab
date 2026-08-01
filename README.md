# Claude Code Skills Lab

A hands-on dummy repository for learning:

- `CLAUDE.md` project memory
- Project Skills in `.claude/skills/`
- Direct skill invocation
- Skill supporting files and arguments
- Permissions and hooks
- Git-based testing
- Sharing a Skill through a repository
- Later packaging as a plugin

## Lab 0 — Prerequisites

Install Python 3.11+, Git, and Claude Code. Confirm:

```bash
python --version
git --version
claude --version
```

## Lab 1 — Start the repository

```bash
cd claude-code-skills-lab
python -m venv .venv
```

Activate it:

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Then:

```bash
python -m pip install -r requirements.txt
git init
git add .
git commit -m "Initialize Claude Code skills lab"
claude
```

Inside Claude Code, run:

```text
/doctor
```

Then ask:

```text
Explain this repository, its CLAUDE.md, its Skills, and its hook. Do not edit anything.
```

## Lab 2 — Run the first Skill

Inside Claude Code:

```text
/pr-readiness-review
```

Because there is no change yet, Claude should explain that there is little or no diff to review.

## Lab 3 — Create a real code change

Ask Claude:

```text
Add a function named change_failure_rate to app/metrics.py. It should calculate failed production deployments divided by total production deployments as a percentage. Validate negative values, reject failures greater than total deployments, return 0 when total deployments is 0, and add complete pytest coverage. Show me the plan before editing.
```

After Claude edits the files, the PostToolUse hook should run the tests automatically. Review every change with:

```text
Show me git diff and explain every changed line.
```

Then invoke:

```text
/pr-readiness-review focus on boundary cases and regression risk
```

## Lab 4 — Deliberately create a defect

Ask Claude:

```text
Modify defect_escape_rate so that total_defects equal to zero causes division by zero. Do not change tests.
```

This is intentionally bad. Observe the hook failure. Then run:

```text
/pr-readiness-review focus on test failures
```

Next ask Claude to restore the correct implementation and rerun tests.

## Lab 5 — Create a new Skill yourself

Inside Claude Code:

```text
Create a project-level Skill named delivery-metric-explainer under .claude/skills/delivery-metric-explainer/.

It must:
- Explain a named delivery metric in simple language
- Give its formula
- Identify source-system fields needed
- Provide one worked example
- Explain one misuse or limitation
- Never modify code
- Be directly invocable with /delivery-metric-explainer

Use $ARGUMENTS as the metric name. Show me the proposed SKILL.md before writing it.
```

Then test it:

```text
/delivery-metric-explainer review turnaround
```

## Lab 6 — Test release-note generation

Create a second commit after your metric change:

```bash
git add .
git commit -m "Add change failure rate metric"
```

Then invoke:

```text
/release-notes HEAD~1..HEAD
```

Check that Claude does not invent ticket numbers or deployment evidence.

## Lab 7 — Improve the Skill

Try three evaluations:

1. A clean small change with passing tests.
2. A business-logic change with no tests.
3. A failing test or security-sensitive change.

For each run, record:

- Did it trigger only when requested?
- Did it read the checklist?
- Did it run tests?
- Did it separate facts from hypotheses?
- Was the risk rating reasonable?

Edit the Skill description or procedure based on failures. Claude Code watches Skill text changes, though creating a new top-level Skill directory may require restarting the session.

## Lab 8 — Deploy/share the Skill

### Team/repository deployment

Commit `.claude/skills/` and `.claude/settings.json` to Git. Anyone cloning the repository receives the project Skills. Review shared hooks and permissions before committing them.

### Personal deployment

Copy a Skill folder to:

```text
~/.claude/skills/<skill-name>/SKILL.md
```

This makes it available across your local projects.

### Organization-scale deployment

Package Skills, hooks, agents, or MCP configuration as a Claude Code plugin and distribute it through a plugin marketplace. Do this only after the project-level Skill is stable and evaluated.

## Safety notes

- Never commit API keys or personal tokens.
- Start with read-only Skills.
- Keep approval, merge, deployment, and destructive operations human-controlled.
- Treat AI review as a first pass, not final approval.
- Review `.claude/settings.json` before accepting permissions or hooks.
