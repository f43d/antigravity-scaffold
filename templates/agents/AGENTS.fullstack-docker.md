# AGENTS.md — <project name> (FastAPI + React + Docker)

<2–4 sentences: what the app does, who uses it, and where it runs (e.g. local Mac dev + PVE LXC Docker).>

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

- `backend/` — FastAPI Python service, data adapters, and `tests/`.
- `frontend/` — React + TypeScript + Vite web UI (`src/`).
- `data/` — local persistent cache / SQLite volume (gitignored; mounted to `/app/data` in Docker).
- `Dockerfile` & `docker-compose.yml` — single-container or multi-stage deployment for PVE LXC.
- `docs/` — `DECISIONS.md`, `HANDOFF.md`, `OPERATIONS.md`, `ARCHITECTURE.md`, `sessions/`.

## Commands

```bash
# Backend tests
python3 -m pytest backend/tests -q
# Frontend typecheck & production build
npm --prefix frontend run build
# Docker build & launch (target PVE LXC)
docker compose up -d --build
# End-of-day snapshot
python3 scripts/end-of-day.py --markdown
```

## Conventions

- Keep API schemas typed (Pydantic v2 in FastAPI; strict TypeScript interfaces in `frontend/src/types`).
- Comment the *why* on non-obvious financial/domain math or external API quirks (`docs/CODE-COMMENTS.md`).
- Never hardcode host IPs, credentials, or OAuth tokens — pass endpoints via environment variables (`.env` / `docker-compose.yml`).

## Skills

Before non-trivial UI or domain work, activate matching installed Antigravity skills (e.g. `impeccable` for frontend UI craft, domain skills for data APIs).

## Testing & Definition of Done

- Backend tests (`pytest`), frontend build (`tsc` + `vite build`), and scaffold checks must pass before completion.
- Verify UI flows and API endpoints against live or representative data before marking done.

## Prohibitions

- Never commit `.env`, SSH keys, tokens, account numbers, or runtime cache files in `data/`.
- Never `rm -rf` → use `rm -r <specific path>`.
- Never touch the Proxmox VE host (`pct`, `qm`, `pvesh`); deploy only inside the target LXC/VM.

## Commits & PRs

- `<type>(<scope>): <summary>` with `Co-authored-by: Antigravity <noreply@google.com>`.
- Push via repo-scoped SSH deploy key (`git@github-<repo>:f43d/<repo>.git`).

## When to Stop and Ask

- Changing core architecture, adding heavy dependencies, altering Docker ports/volumes, or contradicting `docs/DECISIONS.md`.
