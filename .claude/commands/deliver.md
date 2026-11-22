---
description: Cut a master visual into every format and prepare the delivery
---

Master file and client: $ARGUMENTS

1. Check the master's size. If it's smaller than A3 at 300 dpi (3508×4961) and print is needed, warn me and **ask** before continuing.
2. If the key subject isn't obviously centred, ask where it is. The anchor decides whether crops survive (left third = `--anchor 0.33 0.5`).
3. Run:
   ```
   python3 scripts/crop.py <master> --out delivery/<client>/<date> --anchor <x> <y>
   ```
4. Run a second pass with `--guides` into `delivery/<client>/<date>/_check/` to confirm safe areas on story and 16:9. Guide files **never** go to the client.
5. List what was delivered and anything that's blocked.
