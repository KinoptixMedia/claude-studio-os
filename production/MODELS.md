# MODELS: which image/video tool for which job

<!-- Tools change every month. This file is a routing table you keep current, not a ranking.
     Fill in what YOU actually use and have tested. Rows below show the structure. -->

| Job | Tool (yours) | Why | Watch out for |
|---|---|---|---|
| Photoreal hero, no text | [tool] | best realism you've tested | hands, product details drift |
| Editing a real photo (background, light) | [tool] | keeps the product real | over-smoothing |
| Series with consistent character/product | [tool with references] | reference images | needs 2–3 good refs |
| Layout with text on the image | [tool good at text] | readable type | always proof spelling and diacritics |
| Short video from a still | [tool] | | motion artifacts on faces |

## Rules
- If the client must not look AI-made: generate **plates** (backgrounds, light, texture), not finished visuals, and composite real product photos.
- If the client has a photo archive, prefer editing over generating.
- Record model and seed for every shipped asset in `production/log/`.
