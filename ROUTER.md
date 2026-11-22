# ROUTER: one page

**Session entry:** latest `*_status.md` → this file → the task file.
Nothing goes to a client or gets published until the owner says so.

## Goal → where

| Goal | Command / layer | Files |
|---|---|---|
| What to do today, priorities, go/no-go | `/status` | latest `*_status.md`, this file |
| New client | `/new-client` | `clients/_template/` → `clients/<slug>/` |
| Prompt cards for a brief | `/prompts` | `production/MODELS.md`, `production/prompts/TEMPLATES.md`, client DNK |
| Is this draft ready to ship? | `/ready` | `.claude/skills/ready-gate/SKILL.md` |
| Cut a master visual into all formats | `/deliver` | `scripts/crop.py` |
| Weekly review and log of winners | `/weekly` | `production/log/<slug>-winners.md` |
| Offers and pricing | — | `offers/` |

## One owner per task
Don't run research, strategy and production on the same task in parallel. Finish, log, move on.

## Hygiene
- **Status rotation:** only the newest `*_status.md` lives in the root. When you write a new one, move the previous one to `archive/status/`.
- **Client facts live in one place:** price, phase and notes only in `clients/<slug>/DNK.md`.
- **Weekly truth check** (answer it in every new status file): *Did I actually open ROUTER.md to start my sessions this week, or did I go around it?* An honest "no" means the system has grown too heavy, not that it needs another layer.
