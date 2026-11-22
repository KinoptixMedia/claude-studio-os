---
description: Write model-specific prompt cards for a brief
---

Brief: $ARGUMENTS

Before writing, read:
- `production/MODELS.md` (routing and limits)
- `production/prompts/TEMPLATES.md` (structure per job)
- `clients/<client>/DNK.md` if the client exists, especially "Never do"
- the last 5 rows of `production/log/<client>-winners.md`

Then:
1. **Pick the tool** from the routing table and say why in one sentence.
2. **Write 3 variants**: three different shots, hooks or light setups, not three rewordings.
3. **End every prompt with what must not be in the frame.**
4. If the client must not look AI-made, write prompts for **plates** (background, light, texture), not finished visuals.
5. Save the cards to `clients/<client>/content/YYYY-MM-DD_<topic>-prompts.md` with an empty `seed` field per card.

Don't generate images yourself. Rendering is done by a person in the tool.
