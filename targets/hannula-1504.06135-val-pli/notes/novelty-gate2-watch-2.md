# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/hannula-1504.06135-val-pli/` (`arXiv:1504.06135v2`, *ACM TOCL* **19**(1), Art. 2, pp. 2:1–2:14, 2018, `doi:10.1145/3157054`; *MFCS 2015* `doi:10.1007/978-3-662-48057-1_21`, `PLcomp.tex` L459–469 & L720–722)
- **Claim checked:** Unquantified `VAL(PLI)` is **`coNEXPTIME^{NP}`-complete** (`Π_2^{EXP}`-complete) under both lax and strict team semantics (already in `PL[⊥, dep]` with one unconditional independence atom; pure `PL[⊥]` & `MLInd` upper bound explicitly disclaimed).
- **Timestamp:** `2026-12-21T23:37–23:39Z`
- **Role independence:** `watch-2` ≠ author (`attack-2`), ≠ Step-0 helpers (`watch-3`, `pli-lit`), and ≠ Gate 1 checker (`check-2`, `#1801` Gate 1 `PASS`).
- **Verdict:** **`PASS`** (independent Gate 2 sweep confirms zero prior resolution of unquantified `VAL(PLI)` across 2015–2026).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "independence logic"`: unrelated hits (`NIP Fields`, etc.).
- `.venv/bin/python tools/novelty_grep.py`: `"1504.06135"` (`0/380`), `"VAL(PLI)"` (`0/380`).

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):** `1504.06135` (`0`), `"propositional independence logic" AND "validity"` (`0`), `"VAL(PLI)"` (`0`).
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted):** `"propositional independence logic" AND "validity"` (`200/0`). *(Disclosed timeouts: `"1504.06135"` & `"independence logic" AND "coNEXPTIME"` timed out; note Step-0 `pli-lit` got `8/8` Zenodo `200/0`.)*
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`):** `"1504.06135"`, `"VAL(PLI)"`, `"propositional independence logic"`, `"coNEXPTIME independence"` -> all `0`.
- **GitHub `search/issues` (unquoted):** `1504.06135` (`0`), `coNEXPTIME independence logic` (`0`), `propositional independence logic validity` (`174` generic word-noise hits, top 4 unrelated), `VAL PLI team semantics` (`32` generic hits, top 4 unrelated).
- **HexagonMath & HAL:** `"independence logic"` & `"1504.06135"` -> all `0` (`HX` returned `200`, `0` items — SPA note logged by `pli-lit`).
- **`tools/arxiv_fetch.py query`:** `all:"independence logic" AND all:"coNEXPTIME"` (`0`), `all:"propositional independence logic" AND all:"validity"` (`0`). *(Note `OR all:"PL[⊥]"` hit `4,573` tokenization noise.)*
- **`search_web` & `WRS`:** Checked `"VAL(PLI)"`, `"Hannula" "Kontinen" "Virtema" "Vollmer" "independence logic"`, `"World Research State" OR "WRS-P" "independence logic"`. Confirms `VAL(PLI)` still recorded as `NEXPTIME`-hard / in `coNEXPTIME^{NP}`.

## 3. Citation Graphs
- **Semantic Scholar (`/citations`):** **`DOI:10.23638/LMCS-15(2:4)2019` (`Han19`) -> `12/12 next=None`** (`2605.31269`, `2512.15680`, `2409.18667`, `1709.05253`, `1610.02710`, `1609.06951`, `1602.05040`, `10.1145/3356043`, `10.15488/9376` Lück 2020, etc. — all distinct from unquantified `VAL(PLI)`).
- **OpenCitations v2 (`/citations`):** `10.1145/3157054` (`25`), `10.23638/LMCS-15(2:4)2019` (`2`).

## 4. Disclosed Coverage Gaps / Residuals for Gate 3
- `CrossRef` (`10.1145/3157054`, `10.1007/978-3-662-48057-1_21`, `10.23638/LMCS-15(2:4)2019`, `10.15488/9376`): `HTTP 429`.
- `S2[10.1145/3157054]` (`28/28` already closed in `TARGET.md` & `pli-lit`) & `S2[1609.06951]`: `HTTP 429`.
- `OA filter=cites:W2964051209` (`c=41` vs `28`): `HTTP 429` cooldown.
- `Zenodo`: 2 timeouts (`pli-lit` got `8/8 200/0`).
- `5` paywalled VoRs (`3157054`, `exac070`, `3471618`, `104759`, `s00153-024-00957-y`); `DBLP` Anubis PoW.
