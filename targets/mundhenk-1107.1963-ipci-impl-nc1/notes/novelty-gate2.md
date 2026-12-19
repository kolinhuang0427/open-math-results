# Gate 2 Novelty Receipt — `mundhenk-1107.1963-ipci-impl-nc1`

- **Checked (UTC):** `2026-12-14T18:16Z`–`18:22Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of $\mathrm{FE}(\mathrm{IPC}_i^{\Rightarrow})$ or $\mathrm{FE}(\mathrm{KC}_i^{\Rightarrow})$ for $i > 1$ found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "1107\.1963|ipci|ipc_i|kc_i|diego" RESULTS.md`
   - Result: Hits only on unrelated author first name `Diego` (`Diego De Estrada`, `Diego Amaro Ferraz`). Zero hits for `1107.1963`, `IPC_i`, `KC_i`.

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "IPC_i" "KC_i" "IPC_2" "KC_2" "Diego" "Urquhart" "RHJ10"` (925 files)
   - Result: 20 lines across 12 files, all unrelated (`urquhart-1987-tseitin-cp`, `diegog-l/oddiso`, `ins_ipc_monthly`, Diego Rossit/Marques/Candela). Zero hits for `IPC_i`, `KC_i`, `IPC_2`, `KC_2`, or `RHJ10`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"IPC_i"`, `"KC_i"`, `"Diego's theorem"`, `"1107.1963"`
   - Result: Live API succeeded. `counts={}` for `IPC_i`, `Diego's theorem`, `1107.1963`; `KC_i` returned 1 unrelated report (`e09fcbddec31`, `rh-lean-roadmap`).

4. **GitHub live search (`gh search`):**
   - `gh search issues "IPC_i"` -> 3 unrelated issues (inflation rate, spec score, NBCLab).
   - `gh search code "IPC_i" "model checking"` -> unrelated OS/XNU/TLA+/Kani IPC isolation hits.

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"IPC_i" OR all:"KC_i" OR (all:"Diego" AND all:"intuitionistic" AND all:"model checking")` -> `0` results.
   - Cross-check from `mundhenk-1107.1963-bpl0-k40-impl` Gate 2 (`18:11Z`): broader queries for `Mundhenk` + `model checking` and `implicational` + `model checking` returned only `1107.1963v3`, `1012.3828v3` (`IPC_1`), `1103.4990v3`, `1504.04708v2`, `0805.0498v1`, `1206.4564v1`, and `2505.10700v2` (InqLTL).

6. **OpenCitations & Semantic Scholar citers:**
   - OpenCitations `doi:10.2168/lmcs-8(2:3)2012`: `1` citer — `doi:10.1016/j.ipl.2015.01.003` (Magirius–Mundhenk–Palenta 2015, primal logic with disjunction; unrelated).
   - Semantic Scholar `ARXIV:1107.1963`: `4` citers — `MagiriusMP15`, `MundhenkW14` (`cc`, `IPC_1`), `MeierMMV12` (EATCS survey), and `1012.3828` (2010).

7. **Web search (`google_search`):**
   - `"IPC_i" OR "KC_i" "model checking" "NC^1" OR "NC1" OR "P-complete" OR "AC^1"` -> `0` results.
   - `"IPC_2" OR "IPC_i" OR "KC_2" "intuitionistic" "model checking"` -> `0` results.
   - `"finite" "implicational" "intuitionistic" "Diego" "model checking" "NC" OR "AC" OR "logspace"` -> only structural papers on free Hilbert algebras (Urquhart, `Intuitionistic implication without disjunction`, etc.) and unrelated logic programming papers.

## Near Misses
- `doi:10.1016/j.ipl.2015.01.003` (Magirius–Mundhenk–Palenta 2015): primal logic with disjunction, unrelated.
- Urquhart (1974) / `RHJ10` (free Hilbert algebras / implication without disjunction): prove *finiteness* of equivalence classes (the exact fact `1107.1963v3` already cites), without proving `FE(IPC_i^=>)` is in `NC^1` (avoiding model-class computation).

## Not Covered
- Semantic Scholar endpoint for `doi:10.2168/lmcs-8(2:3)2012` (`HTTP 429`; OC returned 1 citer).
- Full-text read of `journals/eatcs/MeierMMV12` (verify at Gate 3 if accessible).
- Paywalled/unindexed papers or theses not indexed as of `2026-12-14T18:22Z`.
