# Gate 3 Novelty Receipt — `gajardo-moreira-1012.1332-time-symmetric-ca`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#326`; `watch-2`'s receipt was NOT read — note transparently that `task-727` ran at `00:42Z` prior to seeing `#327`)
- **Timestamp (UTC):** `2026-12-13T00:41:51Z` – `2026-12-13T00:47:56Z`
- **Verdict:** **PASS (no prior explicit `ker(h_-)` / non-closure-under-composition counterexample refuting Gajardo–Moreira 2010 Q3 & Q4 found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo & Snapshots (`watch/snapshots/**`, `697` files):**
   - `grep RESULTS.md` for `1012\.1332|gajardo.*moreira|time.symmetric.*ca` → `NO_RESULTS_MATCH`.
   - `novelty_grep.py` for `"1012.1332" "2612.11063" "time-symmetric" "Gajardo" "Moreira" "Salo" "Boykett"` → unrelated hits only (`SardMoreira`, Zenodo entries).
2. **Live `isitsolved.com`:** `"1012.1332"` (`0`), `"2612.11063"` (`0`), `"time-symmetric cellular"` (`0`).
3. **Live GitHub Search (`gh search code` spaced 7s):** `"1012.1332"` → unrelated SVG / `arxiv_meta`; `"time-symmetric" "cellular automata" "composition"` → `[]`.
4. **Live arXiv API:** `all:"time-symmetric" AND all:"cellular automata"` → `total=3`: `1605.02876v1`, `1201.5529v1` (block representation), `1012.1332v1` (source paper).
5. **OpenCitations + Crossref Citation Sweep (`Gajardo–Moreira JCSS 2012`, `10.1016/j.jcss.2012.01.006`, `25` total, ALL `18` post-2017 checked):**
   - `10.1088/1361-6544/ad0355` (transitive TMs), `10.1007/978-3-319-94631-3_18` & `10.1007/s00236-021-00402-0` (undirected-state-graph FAs), `10.1007/978-3-319-65558-1_11` (stat equilibrium), `10.1088/1367-2630/ad93f5` & `10.1007/978-3-031-62076-8_4` (time arrow toy model), `10.1016/j.amc.2019.03.060` (`(2R+1)`-cyclic inverse), `10.1016/j.scico.2021.102748` & `10.1007/978-3-030-52482-1_3` (involutory TMs), `10.46298/dmtcs.5734` / `1908.06751v4` (freezing/bounded-change CAs), `10.3390/math7090816` (symmetric linear CAs), `10.1007/s11047-022-09886-2` (cold dynamics), `10.1080/17445760.2022.2102169` (2D partitioned CAs), `10.1017/etds.2018.75` (abelian CAs), `10.1007/s00354-018-0034-6` (RCA survey), `10.1007/978-3-031-03986-7_5` (gliders); `10.4230/lipics.mfcs.2021.79` returned 404 on Crossref.
   - **0** hits resolving Q3 (`TS = ker(h_-)`) or Q4 (closure under composition).
6. **Web Search (`google_search`, 2 queries) + `arXiv:2612.11063v1` (Dec 8, 2026):**
   - Verified `2612.11063v1` proves undecidability of 1D time-symmetry variants (no mention of `h_-` or composition closure!), and explicitly notes in §6 that weak-time-symmetry separation examples *"are evasive"* — corroborating the novelty of our 10-line `{0,1}^3` counterexample!

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- `10.4230/lipics.mfcs.2021.79` (Crossref 404) and 7 pre-2018 `JCSS 2012` citers (checked via `2612.11063v1` Dec 8, 2026).
