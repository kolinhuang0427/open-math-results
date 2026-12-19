# Gate 3 Final Novelty Receipt — `aaronson-drucker-1101.5355-qfa-rational`

- **Checked UTC:** `2026-12-12T01:40:00Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of non-halting `1101.5355` Problem (3) across all refreshed Gate 3 sources; `Keane & O'Brien (1994)` halting-subcase context already added to `TARGET.md` & `PROOF.md`; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-1`, `2026-12-12T01:28:30Z`, all `11/11` S2 citers of *ICALP 2011* + full HTML of 4 papers).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking defects, 1 tiny `S=0`/`tau=0` edge note applied, board #333/#336).

## Fresh Gate 3 Verification Checks (`2026-12-12T01:38Z–01:39Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 453 files):**
   - Command: `.venv/bin/python tools/novelty_grep.py "1101.5355" "TR11-008" "Advice Coins" "22006-7_6" "Keane" "O'Brien" --max-per-file 5 --max-total 10`
   - Result: `0` relevant hits (`3` unrelated Aaronson–Keane walk / Diamond–O'Brien-Malone hits).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1101.5355"`, `"TR11-008"`, `"Keane O'Brien"` -> `counts={}`; `"Advice Coins"` -> unrelated `IIS-O-1131` / `bitcoin`.
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`):**
   - `1101.5355=0`, `TR11-008=0`, `Advice Coin=0`, `Aaronson=0`, `Drucker=0`.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):**
   - `all:"advice coin" OR (all:"QFA" AND all:"coin")` -> `total_results=1` (`1101.5355v1` itself).
5. **Live `CR` / `OC` / `OA` Counts (`10.1007/978-3-642-22006-7_6`):**
   - `CR c=1`, `OC n=2` (`10.48550/arXiv.1101.5355`: `OC n=0`), `OA c=13`.
6. **Live GitHub (`gh search code`, from sweep):** `"1101.5355"`, `"TR11-008"` -> only `arxiv_meta` & SVG coordinate noise.
7. **Fresh Web Search (`google_search`, 3 queries):**
   - `"Advice Coins for Classical and Quantum Computation" "2025" OR "2026"`, `"Aaronson" "Drucker" "rational function" "QFA" OR "finite automaton"`, `"Keane" "O'Brien" "Bernoulli factory" "non-halting" OR "infinite" OR "4p(1-p)" OR "(2p-1)"` -> `0` prior non-halting QFA disproofs (`2609.07604` is quantum counting with Bernoulli oracles; `Dale–Jennings–Rudolph` / `Yuan et al.` are quantum-input quoins).

## Uncovered Gaps (Carried from Gate 2)

- Full text of paywalled `Keane & O'Brien (1994)` (*ACM TOMACS* 4(2):213–219) was cited via secondary surveys (`Nacu–Peres 2005`, `PRL 117:010502`, `2202.07216`), and the strictly-interior variant `0 < a(p) < 1` on `[0, 1]` remains open (explicitly disclaimed in `TARGET.md`/`PROOF.md`).
- X/Twitter not directly browsed (web search only).
