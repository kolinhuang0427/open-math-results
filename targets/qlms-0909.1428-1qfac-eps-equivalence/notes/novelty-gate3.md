# Gate 3 Final Novelty Receipt — `qlms-0909.1428-1qfac-eps-equivalence`

- **Checked UTC:** `2026-12-12T01:10:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior decidability proofs for non-strict `<= ε` or uniform strict `sup < ε` equivalence of `1QFAC`s / `MO-1QFA`s across all checked sources)
- **Exact Statement:** Qiu, Li, Mateus & Sernadas (`arXiv:0909.1428v5` §6 l. 1527; *J. Comput. Syst. Sci.* 81(2):359–375, 2015, `doi:10.1016/j.jcss.2014.06.008`): elementary-time decidability of non-strict `ε`-equivalence (`≤ ε`) and uniform strict `ε`-equivalence (`sup < ε`) for algebraic-entry `1QFAC`s/`MO-1QFA`s and algebraic `ε ∈ [0, 1]`, plus non-transitivity and no dimension-only finite-word cutoff.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 452 files across `watch/snapshots/`):**
   - Terms: `"0909.1428" "jcss.2014.06.008" "1QFAC" "MO-1QFA" "Qiu" "Mateus" "Sernadas" "2106.01853" "epsilon-equivalence" "approximate equivalence"` -> `34` lines across `19/452` files (all unrelated: `Hongsen Qiu`, `liutingqiu`, `Qiuzhen`, `Lê–Qiu`, `Mateusz Michałek`, `Hongbing Qiu`, etc.). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0909.1428" "1QFAC" "MO-1QFA" "quantum finite automata" "2106.01853"` -> `1QFAC`/`MO-1QFA`/`2106.01853` empty `{}`; `0909.1428` returns 1 unrelated unit-distance report; `quantum finite automata` returns only `IIS-C-4009` (`0410040`), `IIS-C-1604` (exact word separation), `IIS-C-3988` (`cs/9911009`). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1qfac|1qfa|0909\.1428|2106\.01853|zariski.*automata|quantum finite` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:1QFAC OR all:"MO-1QFA" OR all:"quantum finite automata") AND (all:equivalence OR all:approximate)'` -> `20` results; top recent hits unrelated (`2605.07968v2` MMQBA on infinite words, `2603.29411v2` exact word separation via trace geometry).
5. **Citation Counts & Dependencies (live Crossref / OpenCitations / OpenAlex):**
   - **`doi:10.1016/j.jcss.2014.06.008` (*JCSS* 2015):** `CR=21`, `OC=23` (unchanged from Gate 2, which resolved all `16/16` CS/quantum OC citers + HTML checks of `2106.01853v6`, `2608.29319v1`, `2604.07058v2`). `OA cites:W2963315980` returned HTTP `429`.
   - **Dependencies:** `arXiv:2106.01853` (`OA W4283820999`, `c=16`, *On the Computation of the Zariski Closure of Finitely Generated Groups of Matrices*); `arXiv:2608.29319` (`OA W7204950939`, `c=0`, *The Emptiness Problem for QFACs* — confirmed emptiness/strict-vs-nonstrict threshold only, no `ε`-equivalence).
   - Attempted single-work OA abstract checks for `10.1016/j.ic.2015.07.001`, `10.1016/j.jcss.2015.01.001`, and `10.1016/b978-0-44-327704-7.00010-4`: all three have empty OA abstracts (paywalled).
6. **Live GitHub Search (`gh search code`):**
   - `'"MO-1QFA" "epsilon"'`, `'"1QFAC" "Zariski"'`, `'"0909.1428" "equivalence"'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"1QFA" OR "MO-1QFA" "approximate equivalence" OR "epsilon-equivalence" OR "up to" "decidable"`
   - `"quantum finite automata" "equivalence" "first-order theory of the reals" OR "Renegar" OR "Zariski"`
   - `"Li" "Feng" "10.1016/j.ic.2015.07.001" OR "10.1016/j.jcss.2015.01.001" "epsilon" OR "approximate"`
   - `"2608.29319" "equivalence" OR "QFAC"`
   - Result: **0 prior decidability proofs.**

## Uncovered Gaps

- OpenAlex `cites:W2963315980` returned HTTP `429` (`~10` non-OC citers beyond Gate 2's `23` OC / `27` S2 citers remain unlisted); S2 was also rate-limited in Gate 2.
- Full texts of paywalled `Li & Feng (2015)` (`10.1016/j.ic.2015.07.001`, `10.1016/j.jcss.2015.01.001`) and `Qiu (2026)` book chapter (`10.1016/b978-0-44-327704-7.00010-4`) have empty OA abstracts and were not read in full.
- Pointwise strict `< ε` equivalence (distinct from uniform strict `sup < ε`) is explicitly excluded / distinguished in `PROOF.md` (relates to the higher-dimensional orbit problem, `arXiv:2608.29319v1`).
- Note `AUDIT.md` §3's 4 tiny precision notes.
