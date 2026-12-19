# Gate 2 Novelty Receipt — `ff-1208.2766-tree-ca-open`

- **Checked UTC:** `2026-12-12T03:48:55Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior proofs that right-closing CA of arbitrary radius `r >= 1` on full tree shifts are open across all checked sources)
- **Exact Target:** Gabriele Fici & Francesca Fiorenzi, *Topological properties of cellular automata on trees*, `arXiv:1208.2766` [cs.FL] / *EPTCS* **90**:255–266 (2012), `DOI:10.4204/EPTCS.90.20` (§6 Prop. 37 & §7 p. 266).

## Sources & Exact Queries Checked

1. **Citation Tracking (`OC=6/6`, `S2=5/5`, `OA=7` on `10.4204/eptcs.90.20`):**
   - `OC 6/6`: `Patra–Paul 2026` (`10.1007/978-3-032-18612-6_4`, fixed points), `Aubrun–Béal 2014` (`10.1051/ita/2014018`, tree algebra), `1706.09283v1`, `2006.13415v1`, `Ban–Chang–Wu 2021` (`2110.08960`), `Aubrun–Béal 2013` (`10.1007/s00224-013-9456-1`, sofic tree-shifts).
   - `S2 5/5`: adds `Ceccherini-Silberstein–Coornaert–Fiorenzi–Šunić` (`1212.5951` / `TCS 2013`, decidability) and `CELLULAR AUTOMATA ON CAYLEY TREE` (2012).
2. **Full HTML/PDF Scans of 4 Key Citing Papers:**
   - `arXiv:1706.09283`, `arXiv:2006.13415`, `arXiv:2110.08960`, `arXiv:1212.5951`: ALL `right-closing=0, open map|are open=0`.
3. **Local Watch Snapshots (`456` files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `0` relevant hits.
   - `isitsolved`: `"1208.2766"`, `"Fiorenzi"` -> `counts={}`; `"right-closing tree"` -> `0` relevant.
   - `ECCC 2026`: `Fiorenzi=0, right-closing=0, 1208.2766=0` (`Fici=45` substring false hits).
   - `arXiv` API (`all:"right-closing" AND (all:"tree" OR all:"trees" OR all:"cellular")`): `total_results=2` (orthogonal).
4. **Web Search (`google_search`, 4 queries):**
   - `"right-closing" "cellular automata" "tree" OR "trees" "open"`, `"Fici" "Fiorenzi" "cellular automata" "trees" "right-closing" OR "open"`, `"right-closing" "open map" OR "are open" "tree" OR "full tree shift" OR "regular tree"`, `"Aubrun" OR "Béal" OR "Ban" OR "Ceccherini-Silberstein" "right-closing" "tree" OR "trees"` -> `0` prior proofs.

## Uncovered Gaps (Flagged for Gate 3)

- `S2 arXiv:1208.2766` returned HTTP `429` (`EPTCS 90` cleared `S2=5/5`, `OC=6/6`, `OA=7`).
- Paywalled `Patra–Paul 2026` (`10.1007/978-3-032-18612-6_4`), `Aubrun–Béal` `10.1051/ita/2014018` / `10.1007/s00224-013-9456-1`, and `gh` cooldown (`~03:54 UTC`).
- X/Twitter not directly browsed (web search only).
