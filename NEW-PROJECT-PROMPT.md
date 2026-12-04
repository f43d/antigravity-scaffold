# New Project Deployment — Antigravity Orchestrator Prompt

> Point Antigravity at this file (or run `/new-project`) when starting a new project.
> It gathers requirements, assesses the target PVE LXC/VM, researches skills/MCPs, and
> produces a complete plan for human approval before building anything.

## Hard boundaries

- Never touch the PVE host (`pvesh`, `pct`, `qm`). Deploy only to the user's target LXC/VM.
- Never run `rm -rf`, `shutdown`/`reboot`, or destructive disk commands.
- Never print, copy, or commit secrets (`.env`, private keys, tokens, account numbers).
- Push to GitHub strictly via a repo-scoped SSH deploy key (`~/.ssh/config` host alias `github-<repo>` with `IdentitiesOnly yes`) — never a PAT.
- Whenever presenting multiple-choice questions, **always list every option** and include `(Recommended — <brief reason>)` on the recommended option (plus `Type your own answer`).

## Stages — complete in order; gate execution on Stage 6 human approval

### Stage 0 — Load context
Read `AGENTS.md`, `docs/SCAFFOLD-EVOLUTION.md`, `.agents/`, and any target/reference repos.

### Stage 1 — Gather requirements (MCQ Q&A)
Cover: (1) target repo(s), (2) PVE LXC vs VM target, (3) purpose & users, (4) data/persistence volumes, (5) ports/reverse-proxy, (6) CPU/RAM/disk budget, (7) constraints. Confirm full summary with the user.

### Stage 2 — Assess target
Reconcile stack requirements (RAM, CPU, storage, network access to sibling LXCs like `agent-lxc`) against the target LXC/VM and give one clear recommendation.

### Stage 3 — Research best path & skills
Audit installed Antigravity plugins/skills and Marketplace (`search_marketplace`), plus fresh library docs (`Context7` / `search_web`). Outline the exact build & deploy architecture.

### Stage 4 — Repo & SSH deploy key setup
Generate a dedicated `ed25519` deploy key for the new GitHub repo, save it in `~/.ssh/` with a `Host github-<repo>` alias in `~/.ssh/config`, and give the user the `.pub` key. **Wait until confirmed.**

### Stage 5 — Choose execution mode
Ask whether the user prefers **interactive** (check in at each milestone) or **autopilot** (execute approved plan end-to-end and report). Stage 6 approval applies in both modes.

### Stage 6 — Present the full plan
Present architecture, directory layout, API/UI design, Docker/LXC deployment config, verification tests, and rollback/day-2 ops.
**STOP. Do not generate project code or Docker files until the human approves.**

### Stage 7 — Execute (after approval)
Instantiate `AGENTS.md` from `templates/agents/`, copy `.agents/`, `scripts/`, `SCAFFOLD-VERSION`, and `docs/`, build and verify tests + runtime, and wrap up with `/call-it-a-day`.
