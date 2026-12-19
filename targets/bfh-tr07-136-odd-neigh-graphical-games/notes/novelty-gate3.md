# Gate 3 Final Novelty Receipt — `bfh-tr07-136-odd-neigh-graphical-games`

- **Checked UTC:** `2026-12-12T00:52:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior NP-completeness proofs for odd-sized neighborhoods `d >= 5` in strongly anonymous / self-symmetric 2-payoff graphical games across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `2026-12-12T00:42:30Z`, `OA 10/10` & filtered `S2 14/14` of *TCS 2011* `10.1016/j.tcs.2010.11.002`).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking defects, 2 minor wording notes, board #196).

## Fresh Gate 3 Verification Checks (`2026-12-12T00:51Z–00:52Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 451 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-136" "2010.11.002" "strongly anonymous" "self-symmetric" --max-per-file 5 --max-total 10`
   - Result: `0` lines across `0/451` files.
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"TR07-136"`, `"self-symmetric graphical"` -> `counts={}`; `"Brandt Fischer Holzer"` -> only our own sibling `IIS-C-3626` (`TR08-077` iterated dominance).
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`):**
   - `TR07-136=0`, `graphical game=0`, `self-symmetric=0`, `strongly anonymous=0`, `pure Nash=0`.
4. **Live OpenAlex Citation Count:**
   - `W213346468` (`10.1016/j.tcs.2010.11.002` / `WINE 2008`): `cited_by_count=11` (unchanged from Gate 2).
5. **Fresh Web Search (`google_search`, 2 queries):**
   - `"Equilibria of Graphical Games with Symmetries" "2025" OR "2026"`, `"Brandt" "Fischer" "Holzer" "odd" "graphical" "2024" OR "2025" OR "2026"` -> `0` prior resolutions (`arXiv:2501.08905v1` confirmed normal-form symmetry finding).

## Uncovered Gaps (Carried from Gate 2)

- Full text of `Felix Fischer (2009)` PhD thesis (`10.5282/edoc.10359`) and paywalled `10.1016/j.jet.2022.105549` / `10.1016/j.mathsocsci.2018.06.003` not read in full.
- Unfiltered S2 list of remaining 8 older non-keyword citers returned HTTP `429`.
- X/Twitter not directly browsed (web search only).
