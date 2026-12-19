# Gate 2 Novelty Receipt — `gainutdinov-1412.6761-1abca-alternation-hierarchy`

- **Checked UTC:** `2026-12-12T02:48:30Z`
- **Checker:** `watch-3` (per board `#492`)
- **Verdict:** **`PASS`** (0 prior proofs of a strict alternation hierarchy for one-way blind-counter automata with or without `ε`-moves across all checked sources)
- **Exact Target:** Masaki Nakanishi, Abuzer Yakaryılmaz & Aida Gainutdinova, *New results on classical and quantum counter automata*, `arXiv:1412.6761v4` [cs.FL] / *CIAA 2015* / ***DMTCS* 21(4):12 (2019), `DOI:10.23638/DMTCS-21-4-12`**, §4 final sentence (`.tex` l. 858): strict 4-tier hierarchy Levels `0 ⊊ 1 ⊊ 2 ⊊ 3` without `ε`-moves (1 blind counter beating arbitrary constant `k >= 1` counters) + Level 1 separation with `ε`-moves (all `k >= 1`).

## Sources & Exact Queries Checked

1. **Complete Forward Citation Scans (`DOI:10.23638/DMTCS-21-4-12` & `ARXIV:1412.6761`):**
   - `S2` (`DMTCS-21-4-12` & `ARXIV:1412.6761`): **`2/2` citers** (`2025` `10.3390/quantum7020024` *Theory and Applications of Quantum Hashing*; `2015` `1502.01462` *Unary probabilistic and quantum automata on promise problems*, already HTML-checked clean!).
   - `OC`: `1/1` citer. `OA`: `cited_by_count=2` (`updated: 2026-12-11`).
   - Verified `dmtcs.episciences.org/en/articles/5788` matches `arXiv:1412.6761v4` (`2019-09-25`).
2. **Co-Authors & Related Literature (`google_search`, 7 queries):**
   - Checked Masaki Nakanishi's Yamagata University faculty pub list (`2014–2023`), Abuzer Yakaryılmaz's DBLP/ResearchGate/PhD thesis, *CIAA 2015* (`[NY15]`, preliminary version superseded by `1412.6761v4`), `Demirci–Hirvensalo–Reinhardt–Say–Yakaryılmaz` (*LMCS* 15(3):22, 2019 — emptiness undecidability of alternating 1-counter/PAFA/QFA, not blind-counter alternation hierarchy), `Finkel 2010` (Wagner/Wadge `ω`-languages, orthogonal), and `Zetzsche 2014` (`1409.7922`, stacked counter automata, orthogonal) -> **`0` collisions**.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files):**
   - `"1412.6761" "DMTCS-21-4-12" "1ABCA" "1BCA" "blind-counter" "blind counter" "alternation hierarchy" "Nakanishi"` -> `7` unrelated lines (`2612.09554v1` Petri net grammars, GigaLean SHAs, HexagonMath UUID).
4. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"1412.6761"`, `"blind counter"`, `"Nakanishi"` -> all `{}`.
   - `ECCC 2026`: `1412\.6761|blind[- ]?counter|1ABCA|alternation hierarchy|Nakanishi` -> `0` hits.
   - `arXiv`: `all:"1412.6761" OR (all:"alternation hierarchy" AND all:"blind" AND all:"counter") OR all:"1ABCA"` -> `0` results.
   - `gh search code`: `"1412.6761"` -> `10` unrelated noise/bibliography hits.

## Uncovered Gaps (Flagged for Gate 3)

- `gh search code '"1ABCA" "alternation"'` returned HTTP 429 (`retry after 275s`) — re-run at Gate 3.
- *CIAA 2015* (`[NY15]`) LNCS DOI not separately queried for citations (superseded by `1412.6761v4` / `DMTCS-21-4-12`!).
- Also worth checking `10.1007/978-3-642-31606-7_33` / `10.14736/kyb-2014-1-0066` and `Demirci–Hirvensalo–Reinhardt–Say–Yakaryılmaz` (*LMCS* 15(3):22, 2019) PDFs/abstracts in Gate 3, plus classical blind-counter alternation (`Greibach 1978` / `Ibarra` / `Chandra–Kozen–Stockmeyer` / `Fischer–Meyer–Rosenberg`).
- Explicitly disclaimed open in `PROOF.md`: infiniteness at levels `d >= 4` without `ε`-moves, and levels `d >= 2` *with* `ε`-moves.
