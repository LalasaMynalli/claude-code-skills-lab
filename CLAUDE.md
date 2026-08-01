# Delivery Metrics Lab

## Purpose
This repository is a hands-on lab for learning Claude Code project instructions, Skills, testing, hooks, Git workflows, and deployment/sharing patterns.

## Technology
- Python 3.11+
- pytest
- Standard library only in application code

## Commands
- Install: `python -m pip install -r requirements.txt`
- Test: `python -m pytest -q`
- Run report: `python -m app.report`

## Engineering conventions
- Add type hints to public functions.
- Add or update tests for business-logic changes.
- Do not claim a command passed unless you actually ran it.
- Never place credentials or tokens in committed files.
- Keep pull requests small and explain delivery risk.
