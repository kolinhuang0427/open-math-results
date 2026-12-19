# Gate 2 Novelty Receipt — `chakrabarti-1712.01330-memory-rand-eq`

- **Checked UTC:** `2026-12-12T03:00:52Z–03:02:35Z`
- **Checker:** `gate2-1`
- **Verdict:** **`PASS`** — **0 published papers, preprints, or public repositories** found proving the `Ω(n²)` (or `Ω̃(n²)`) randomized pairwise-equality-query lower bound for `MEMORY` (`arXiv:1712.01330v2`, Jan 25, 2018 / Dartmouth `TR2018-860`, Jun 1, 2018, `concl.tex` L11).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 632 files):**
   - Terms: `"1712.01330"`, `"TR2018-860"`, `"Memory Game"`.
   - Result: **0 hits across 632 files**.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"1712.01330"`, `"Memory Game"`.
   - Result: **0 hits** (`{}`).
3. **arXiv (`tools/arxiv_fetch.py`):**
   - Metadata fetched for `2306.15817v1` (Yu–Zhan 2023) and `2002.08944v5` (Hamoudi–Magniez, *ToCT* 2023).
4. **Citation Tracking (`DOI:10.48550/arXiv.1712.01330`):**
   - **Semantic Scholar: ALL 4/4 citing works fetched and screened:**
     1. `2023 | Randomized vs. Deterministic Separation in Time-Space Tradeoffs of Multi-Output Functions` (`2306.15817`, Yu–Zhan) — cites `[CC17]` as background; studies deterministic vs randomized BP tradeoff for a *different* multi-output function.
     2. `2020 | Tight Time-Space Lower Bounds for Finding Multiple Collision Pairs and Their Applications` (`10.1007/978-3-030-45721-1_15`, Dinur, *Eurocrypt 2020*) — optimal `T²S = Θ(K²N)` for finding `K` collisions in uniformly random functions (NOT pairwise-equality-query lower bound for `MEMORY`!).
     3. `2020 | Quantum Time–Space Tradeoff for Finding Multiple Collision Pairs` (`2002.08944` / *TQC 2021* / *ToCT 2023*, Hamoudi–Magniez) — quantum `T³S ≥ Ω(K³N)` for multiple collisions.
     4. `2020 | Quantum Time-Space Tradeoffs by Recording Queries` (duplicate alias of `2002.08944`).
5. **Web Search (`google_search`, 4 queries across 2 batches):**
   - Covered `"1712.01330"` / `"TR2018-860"` + `Chakrabarti` + `Memory Game` + `randomized`, `"Memory Game" "equality queries" "randomized" "Omega(n^2)"`, and Dinur 2020 / `2609.10808` (Sep 2026 quantum collision-finding lower bound for label-symmetric / equality-query algorithms — unrelated problem: single collision in random `f: [M] → [N]`, not matching-recovery `MEMORY`!).

## Near Misses Reviewed

- **Dinur (*Eurocrypt 2020*, `10.1007/978-3-030-45721-1_15`):** Proves `T²S = Θ̃(K²N)` classically for finding `K` collisions in random functions (standard query model, not randomized `Ω(n²)` pairwise-equality queries for `MEMORY`).
- **`arXiv:2609.10808` (Sep 11, 2026, *"Tight Time-Space Lower Bounds for Collision Finding and Element..."*):** Quantum time-space lower bound for label-symmetric (including equality-query) algorithms finding a *single* collision in a random function — completely different problem/model.
- **Yu & Zhan (`arXiv:2306.15817`, Jun 2023):** Separates randomized vs deterministic oblivious BPs on a different multi-output promise/total function.

## Uncovered Gaps

- **`gh search code "1712.01330"` (live retry at `03:02:48Z`):** Succeeded with 0 relevant hits (`theoremkb`, `cryptography.academy` eprint `2020_229` ref list, `psyarxiv_metacheck`, wave data, GDMC2024). (`"TR2018-860"` not re-run due to shared cooldown.)
- OpenAlex free daily IP budget was exhausted earlier; relied on S2 (4/4 citers).
- X/Twitter not directly browsed.
