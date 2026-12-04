# AGENTS.md — <project name> (TypeScript web)

<2–4 sentences: what, who, where.>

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

- `src/` — app source.
- `src/api/` — generated API client (regenerate, never hand-edit).
- `src/generated/` — other generated code (treat as read-only).
- `tests/` — vitest.

## Commands

```bash
pnpm install          # install
pnpm test             # vitest
pnpm typecheck        # tsc --noEmit
pnpm build            # production build
```

## Conventions

- `pnpm` + `vitest`; TypeScript strict mode on.
- Generated code under `src/api/` and `src/generated/` is owned by the generator.

## Skills

Check the installed skills and MCP servers and use whichever can help — don't hand-roll a
workflow a skill already covers.

## Testing & Definition of Done

- `pnpm typecheck` and `pnpm test` must both pass before finishing.
- Never delete or skip a failing test.

## Prohibitions

- Never hand-edit generated code (`src/api/`, `src/generated/`) — regenerate from the source.
- Never commit secrets or `.env` files.

## Commits & PRs

- `<type>(<scope>): <summary>`.
- Open a PR; don't push to `main` directly.

## When to Stop and Ask

- Changing the API contract / generated code, adding deps, or contradicting a settled decision.