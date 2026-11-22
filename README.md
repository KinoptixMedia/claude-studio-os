# Claude Studio OS

A plain-files operating system for running a small creative studio with
[Claude Code](https://claude.com/claude-code): clients, content production, AI image/video
prompting, quality control and delivery, all in one Git repo of Markdown files.

It's the public, cleaned-up version of the system I use to run my own studio in Belgrade.
No app, no database, no subscription: folders, a few conventions, and Claude Code commands
that read them.

```
claude-studio-os/
├── CLAUDE.md                  who you are, strategy, rules (Claude reads this every session)
├── ROUTER.md                  one page: goal → command → file
├── 2026-01-12_status.md       the only current status file; older ones go to archive/
├── clients/
│   ├── _template/DNK.md       the client's "DNA": single source of truth
│   └── zora-bakery/           a fictional example client
├── production/
│   ├── MODELS.md              which image/video tool for which job (you keep it current)
│   ├── prompts/TEMPLATES.md   prompt structures per job
│   └── log/                   shipped assets and what won, per client
├── offers/                    offer template
├── scripts/crop.py            one master visual → every social and print format
└── .claude/
    ├── commands/              /status /new-client /prompts /ready /deliver /weekly
    └── skills/ready-gate/     devil's-advocate check + pass/fail gate before anything ships
```

## The idea

Most "AI agency" setups fail the same way: knowledge about each client lives in chat history,
prompts are reinvented every week, and nobody remembers which version actually worked. This repo
fixes that with three rules.

1. **One source of truth per client.** Price, tone, audience, "never do" rules and change log all
   live in `clients/<slug>/DNK.md`. Every command reads it first. Nothing gets copied elsewhere.
2. **A factory loop, not one-off prompts.**
   Style lock (DNK + references) → batch of varied drafts → human render → pass/fail rubric →
   ship and log the winner → rebrief from what won.
3. **A human approves everything that leaves.** Claude drafts, checks and organizes; people
   render, shoot and publish.

It also guards against its own bloat: every status file answers *"Did I actually open ROUTER.md to
start my sessions this week?"* An honest "no" means the system got too heavy, not that it needs
another layer.

## Quick start

1. Use this repo as a template (or clone it) and open it in Claude Code.
2. Fill in the bracketed parts of `CLAUDE.md`, including the language Claude should reply in.
3. Fill `production/MODELS.md` with the tools you actually use.
4. Run `/new-client` with what you know about your first client.
5. Start every session with `/status`.

## Commands

| Command | What it does |
|---|---|
| `/status` | Reads the current status and router, proposes at most 3 tasks for today, lists what's blocked |
| `/new-client` | Creates a client folder and DNK from the template; asks about anything it doesn't know instead of guessing |
| `/prompts` | Writes 3 genuinely different prompt cards for a brief, routed to the right tool, respecting the client's "never do" list |
| `/ready` | Runs the ready-gate: devil's-advocate check, then a pass/fail checklist before anything goes to the client |
| `/deliver` | Cuts a master visual into feed, story, 16:9, YouTube and A4/A3/A2 print, with safe-area checks |
| `/weekly` | Logs winners, rotates the status file, updates client change logs, commits |

`scripts/crop.py` needs Python 3 and Pillow (`pip install -r scripts/requirements.txt`).

## Works well with

- [Obsidian](https://obsidian.md): open the repo as a vault to browse clients and logs.
- [balkan-business-starter](https://github.com/KinoptixMedia/balkan-business-starter): websites
  for the local businesses you work with.

## License

MIT. Made in Belgrade by [Kinoptix Media](https://github.com/KinoptixMedia).
