# antigravity-scaffold (v1)

A starter kit for **Google Antigravity** repos that follow a **documented, AI-friendly workflow**, adapted from [`f43d/project-scaffold`](https://github.com/f43d/project-scaffold) (`v3.1.1`) around the **four-layer model**: **rules (`AGENTS.md`) → workspace skills (`.agents/skills/`) → MCP / plugins → task prompt**.

Each repo front-loads its own conventions so every Antigravity session is useful from the first prompt, and a per-day **session log** leaves a written trail of decisions and ops.

## What's inside

```
.
├── AGENTS.md                  # rules for maintaining THIS scaffold (auto-loaded by Antigravity)
├── CLAUDE.md                  # @AGENTS.md import for Claude Code compatibility
├── SCAFFOLD-VERSION           # pinned scaffold version + template provenance
├── templates/agents/          # downstream starter templates (generic / python / ts-web / data / fullstack-docker)
├── .agents/                   # Antigravity subagents (planner / executor / reviewer) & skills (/commands)
├── scripts/                   # stdlib-only Python (end-of-day, check_rules_sync, sync_scaffold)
├── tests/                     # integrity, sync, and end-of-day unit tests
├── .github/                   # CI workflow + CODEOWNERS + issue templates
└── docs/                      # decisions, operations, handoff, sessions, …
```

## Use it in Antigravity

- **Adopt for a new project** — invoke `/bootstrap`, or copy the matching `templates/agents/` starter to root `AGENTS.md`.
- **Deploy a repo to the PVE homelab** — invoke `/new-project` (or read `NEW-PROJECT-PROMPT.md`).
- **Work daily** — `/resume` to load context in ≤10 lines, `/review-change` to audit diffs read-only, `/call-it-a-day` to snapshot progress.

## Test

```bash
python3 -m unittest discover -s tests -v
python3 scripts/check_rules_sync.py
```

## Where the rules live

This README is user-facing. The rules Antigravity follows live in `AGENTS.md` (conventions, commands, definition of done, prohibitions) and the lazily-read files under `docs/`. Read `docs/SCAFFOLD-EVOLUTION.md` for why this scaffold looks the way it does.

## License

MIT — copy, modify, redistribute.
