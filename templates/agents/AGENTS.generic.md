# AGENTS.md — <project name>

<2–4 sentences: what this project is, who it's for, and where it lives (repo URL).>

## Scaffold provenance & update check
Instantiated from `f43d/antigravity-scaffold`; pinned in `SCAFFOLD-VERSION`.
Before changing `AGENTS.md`, `.agents/`, or `scripts/` — or whenever the user asks about scaffold
updates — run `python3 scripts/sync_scaffold.py --check` if it exists. Shared files are
`.agents/agents/*`, `.agents/skills/*`, `scripts/end-of-day.py`, `scripts/check_rules_sync.py`,
`scripts/sync_scaffold.py`, and `CLAUDE.md`. Never overwrite `AGENTS.md` prose, `docs/`,
`README.md`, `CHANGELOG.md`, `.github/`, or project code. Propose a patch, never auto-apply, and
wait for approval.

## Interaction & Check-In Rules
- **Proactive check-in**: Pause and state what you are about to do and why before any non-trivial change.
- **Multiple-choice format**: Always present all options alongside `(Recommended — <brief reason>)` on the recommended option (plus `Type your own answer`).

## Project & Directories

- `<dir>` — <what goes here>.
- `output/` — generated; gitignored.
- Add permanent rules here, not ad hoc in chat.

## Commands

```bash
# install
# test
# lint / typecheck
# build
```

## Conventions

- <naming, layout, secrets, commit style>.
- Secrets live in env vars / a gitignored file, never in the repo.

## Skills

Check the installed skills and MCP servers and use whichever can help — don't hand-roll a
workflow a skill already covers.

## Testing & Definition of Done

- <exact test command(s)> must pass before finishing.
- Never delete or skip a failing test.

## Prohibitions

- Never commit secrets or `.env` files.
- Never run destructive commands without asking.

## Commits & PRs

- Commit style: `<type>(<scope>): <summary>`.
- Open a PR; don't push to `main` directly.

## When to Stop and Ask

- Changing auth, schema, or a settled decision.
- A request contradicts existing code.
- Adding a dependency.