# CLAUDE.md: Studio OS

<!-- Fill in the bracketed parts. Keep this file short: it is read at the start of every session. -->

## Who runs this
[Your name], [studio name]: [what you sell, in one line].
**I control the system. Nothing is published or sent to a client until I approve it.**

## Strategy in three lines
- [Who you sell to]
- [What you sell and at what price range]
- [What you deliberately don't sell]

## Operating doctrine (the factory)
1. **Style lock**: the client's DNK file plus references
2. **Batch**: N prompt cards or drafts, with real variety in hooks and angles
3. **Human render**: generation, shooting and editing are done by people, in the tools
4. **Rubric**: pass/fail against the client's rules, claim-safe
5. **Ship + log**: record model, seed and what won, then rebrief

## Clients
**Source of truth for price, phase and notes is `clients/<slug>/DNK.md`.** This table only points there. Never copy numbers into it.

| Client | Status | Details |
|---|---|---|
| zora-bakery | EXAMPLE | `clients/zora-bakery/DNK.md` |

## Team
- [Name]: [role, how they are paid]
- Rule: team cost stays under [X]% of revenue per client

## Working rules
- Reply in [language]
- **Entry point:** latest `*_status.md` in the root → `ROUTER.md` → the task file
- Image/video model choice: `production/MODELS.md`
- Prompt templates: `production/prompts/TEMPLATES.md`
- File names: `YYYY-MM-DD_name.md`
- Reports → `reports/`, content → `content/`, strategy → `strategy/` inside the client folder
- Offers → `offers/`
- Git: `git pull` at the start of a session, commit and `git push` at the end. Done means in the repo, not only in chat.
