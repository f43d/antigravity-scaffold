# AGENTS.md — antigravity-scaffold (repo self-maintenance)

Single source of truth for maintaining THIS Antigravity scaffold repo. Downstream starter
templates live under `templates/agents/` (instantiated by the `/bootstrap` and
`/new-project` skills). `docs/SCAFFOLD-EVOLUTION.md` is a historical archive —
read it before changing this file, but append rather than rewrite history.

## Project & Directories

- `AGENTS.md` — rules for maintaining the scaffold itself (auto-loaded by Antigravity, ≤24 KB).
- `templates/agents/` — downstream starter templates (generic / python / typescript-web / data-scripts / fullstack-docker).
- `.agents/agents/` — Antigravity subagents (`.agents/agents/planner.md`, `.agents/agents/executor.md`, `.agents/agents/reviewer.md`).
- `.agents/skills/` — workspace skills & slash commands (`call-it-a-day`, `resume`, `bootstrap`, `new-project`, `review-change`).
- `scripts/` — stdlib-only Python helpers (`scripts/end-of-day.py`, `scripts/check_rules_sync.py`, `scripts/sync_scaffold.py`).
- `docs/` — read lazily via `read_file`, never bulk-inlined. `docs/sessions/` — per-day log.
- `CHANGELOG.md` — user-facing release log. `SCAFFOLD-VERSION` — version marker.

## Commands

Run from the repo root:

```bash
# full test suite
python3 -m unittest discover -s tests -v
# single test module
python3 -m unittest tests.test_scaffold_integrity -v
# rule-sync check
python3 scripts/check_rules_sync.py
# scaffold drift check (local self-check)
python3 scripts/sync_scaffold.py --check --from .
# end-of-day snapshot
python3 scripts/end-of-day.py --markdown
```

## Interaction & Check-In Rules

- **Proactive check-in**: Before making a non-trivial change (new feature, refactor, dependency add,
  schema change), pause, explain what you are about to do and why, and wait for user approval.
- **Multiple-choice format**: Whenever presenting multiple-choice options (via `ask_question` or text),
  always show **all** options alongside the recommended option and its brief reason:
  - Option 1 — `<details>` `(Recommended — <brief reason>)`
  - Option 2 — `<details>`
  - Option 3 — `<details>` (+ `Type your own answer`)

## Conventions

- Scripts are stdlib-only Python, single-purpose, each with a docstring and `if __name__ == "__main__":`.
- Commit style: `<type>(<scope>): <summary>`; AI-authored commits carry
  `Co-authored-by: Antigravity <noreply@google.com>`.
- Every backtick-quoted repo path in `AGENTS.md` must exist — `tests/test_scaffold_integrity.py` enforces this.
- Comment the *why* on non-obvious lines (`docs/CODE-COMMENTS.md`), never restate the code.

## Skills

Before non-trivial work, inspect installed Antigravity skills and MCP servers and use whichever fits —
never hand-roll a workflow an existing skill already covers. A repeatable workflow becomes a skill
under `.agents/skills/`.

## Testing & Definition of Done

Run both the full suite and `tests/test_scaffold_integrity.py`; both must pass before finishing.
A change is not done if any test fails or is skipped — fix the code or fix the test, never delete
a failing test.

## Prohibitions

- Never hardcode a PAT, credential, or public IP → use a repo-scoped SSH deploy key (`~/.ssh/config` host alias) or environment variables.
- Never `rm -rf` → use `rm -r <specific path>`.
- Never force-push or `git reset --hard` → open a PR or ask first.
- Never edit `.git/` directly.

## Commits & PRs

- Do not commit or push automatically without user confirmation (or `/call-it-a-day` draft approval).
- Push via the repo-scoped SSH deploy key host alias configured in `~/.ssh/config`.

## When to Stop and Ask

1. Changing `.agents/` subagent tool grants or skill contracts without a `docs/DECISIONS.md` entry.
2. Changing the SSH deploy-key flow.
3. A request contradicts existing code or a settled `docs/DECISIONS.md` entry.
4. The same test fails twice in a row — diagnose root cause before patching.

## On-Demand Documentation

Read only when relevant: `docs/DECISIONS.md`, `docs/HANDOFF.md`, `docs/OPERATIONS.md`,
`docs/ARCHITECTURE.md`, `docs/PERMANENCE.md`, `docs/CODE-COMMENTS.md`, `docs/sessions/` (latest first),
and `NEW-PROJECT-PROMPT.md`.
