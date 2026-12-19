# Gate 3 Final Novelty Receipt — `gainutdinov-1412.6761-1abca-alternation-hierarchy`

- **Checked UTC:** `2026-12-12T03:00:30Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-3`)
- **Verdict:** **`PASS`** (0 prior proofs of a strict alternation hierarchy for one-way blind-counter automata with or without `ε`-moves across all checked sources)
- **Exact Statement:** Masaki Nakanishi, Abuzer Yakaryılmaz & Aida Gainutdinova, *New results on classical and quantum counter automata*, `arXiv:1412.6761v4` [cs.FL] / *CIAA 2015* (`doi:10.1007/978-3-319-22360-5_19`) / ***DMTCS* 21(4):12 (2019), `doi:10.23638/DMTCS-21-4-12`**, §4 final sentence (`.tex` l. 858): strict 4-tier hierarchy Levels `0 ⊊ 1 ⊊ 2 ⊊ 3` without `ε`-moves (1 blind counter beating every constant `k >= 1` counters) + Levels 1–2 with `ε`-moves (all `k >= 1`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files across `watch/snapshots/`):**
   - Terms: `"1412.6761" "DMTCS-21-4-12" "Gainutdinov" "Nakanishi" "blind-counter" "blind counter" "1BCA" "alternation hierarchy" "kBCA" "Reinhardt"` -> `11` unrelated lines (`2612.09554v1` Petri net controlled grammars, GigaLean SHAs, Reinhardt convex-disk conjecture). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"1412.6761" "DMTCS-21-4-12" "Gainutdinova" "blind counter" "alternation hierarchy"` -> `1412.6761`/`Gainutdinova`/`blind counter` empty `{}`; others unrelated (`IIS-O-5283` MSO over pictures, `5522b3943f96` Hassler–Kirgizov). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `1412\.6761|gainutdinov|nakanishi|yakaryilmaz|blind-counter|blind counter|alternation.*counter` -> `0` hits.
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'(all:"blind-counter" OR all:"blind counter") AND (all:alternating OR all:alternation)'` -> `1` orthogonal hit (`1409.7922v1` Zetzsche stacked counter automata downward closures).
   - `1412.6761` confirmed unchanged at `v4` (`2019-09-25`).
5. **Citation Tracking — Closed Gate 2's *CIAA 2015* Gap:**
   - **`DMTCS-21-4-12`:** `CR=1`, `OC=1` (`2025-05-15` `10.3390/quantum7020024`), `S2=2/2`, `OA=2/2` (adding `1502.01462` — **full HTML `len=61,104` verified**: `blind=0, alternation hierarchy=0, 1ABCA|1BCA|kBCA=0`).
   - ***CIAA 2015* (`doi:10.1007/978-3-319-22360-5_19`, `[NY15]`):** **`OC=8/8` ALL resolved:**
     - `2025-05-15` `10.3390/quantum7020024` (*Quantum Hashing*)
     - `2025-05-16` `10.3389/fcomp.2025.1519212` (*Shallow Quantum Fingerprinting*)
     - `2024-07-08` `10.3390/math12132144` (*Hidden Abstract Stack Markov Models*)
     - `2022-04` `10.1142/s012905412241009x` & `2017-08-21` `10.4204/eptcs.252.20` (`1703.04281`, *Exact Affine Counter Automata*)
     - `2017-12-26` `10.1007/s11128-017-1799-0` & `2015` `10.1007/978-3-319-21500-6_20` (*Unary Prob/Quantum Automata on Promise Problems*)
     - **0 collisions.**
6. **Full HTML Scan of `DHRSY19` (`arXiv:1407.0334`, *LMCS* 15(3):22, 2019 — closed Gate 2 gap):**
   - `len=81,839` chars -> `blind=4` (non-hierarchy context), `alternation hierarchy=0, 1ABCA|1BCA|kBCA=0, 1412.6761|NY15|Nakanishi=0`.
7. **Web Search (`google_search`, 7 queries):**
   - Covers `1412.6761`, `DMTCS-21-4-12`, `Klaus Reinhardt`, `Greibach 1978` (*TCS* 7:311–324), `1Σ`/`1Π` `BCA` -> **0 prior proofs**.

## Uncovered Gaps

- `gh search code '"1ABCA" "alternation"'` hit per-minute GitHub HTTP `429` (`retry after ~174s`) in both Gate 2 and Gate 3.
- `kybernetika.cz/content/2014/1/66/` (`10.14736/kyb-2014-1-0066`) rendered JS shell only (not read in full); classical `Greibach 1978` full PDF not re-downloaded.
- Explicit open scope preserved: infiniteness at levels `d >= 4` without `ε`-moves, and incomparability at Level 2 / higher levels `d >= 3` *with* `ε`-moves remain open.
- Note `AUDIT.md` Pass-2 PASS (`0` blocking, `0` minor defects).
