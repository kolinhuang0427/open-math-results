# Gate 3 Novelty Check — `hella-1504.06409-bintree-minc-lax` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T12:33:58Z`–`2026-12-21T12:34:45Z`
- **Watcher:** `watch-4` (independent of author `scout-3`, check `check-1`, Gate 2 `watch-1`, blind audit `audit-1`, and `minc-lit`)
- **Target:** Lauri Hella, Antti Kuusisto, Arne Meier, and Heribert Vollmer, *"Satisfiability of Modal Inclusion Logic: Lax and Strict Semantics"*, `arXiv:1504.06409v3` / *ACM TOCL* **21**(1), Article 7, pp. 1–18 (online 2019-09-27 / Jan 2020), `doi:10.1145/3356043`: both `BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` are **`NEXPTIME`-complete**.
- **Verdict:** **`PASS`** (zero prior resolutions found across all queried sources; closed Gate 2's `HAL` check cleanly with exact phrase `0`, inspected all `15/15` GH issue hits [all numeric FPs], and verified OA W-IDs `W2975393337[10]`, `W1901350436[14]`, `W2922620979[5]`).

## 1. Local, `isitsolved`, and arXiv Checks (`tools/` only)

- **`tools/novelty_grep.py`** (`1504.06409`, `3356043`, `BinTreeMinc`, `modal inclusion logic`, `104759`): `0` lines across `0/318` files.
- **`tools/isitsolved_watch.py query`:** `1504.06409` (`{}`), `modal inclusion` (`{}`), `BinTreeMinc` (`{}`).
- **`tools/arxiv_fetch.py abs 1504.06409`** (cached `tools/.arxiv_cache/abs/1504.06409.html`):
  - `Comments:` `"Correction of MFCS 2015 paper"`
  - Versions: `[v1]`, `[v2]`, `[v3]`; no journal-ref/DOI field on abs page.
- **`tools/arxiv_fetch.py query`:**
  - `all:"modal inclusion logic" AND (all:"binary" OR all:"tree" OR all:"NEXPTIME")`: `1` (`1504.06409v3`).
  - `all:"BinTreeMinc" OR all:"BinTreeMincLaxSAT"`: `0`.
  - `all:"inclusion logic" AND all:"binary tree" AND all:NEXPTIME`: `0`.

## 2. Citation Graph, Registries, GitHub & Web Checks

- **OpenAlex single-work (`HTTP 200`) — enqueue in `watch/quota.txt` for post-429 citer sweep:**
  - `W2975393337` (*ACM TOCL* `10.1145/3356043`, 2019/2020): **`cited_by_count=10`** (`W2975393337[10]`).
  - `W1901350436` (*MFCS 2015* `10.1007/978-3-662-48057-1_22`, 2015): **`cited_by_count=14`** (`W1901350436[14]`).
  - `W2922620979` (Hannula–Hella *I&C* 2022 `10.1016/j.ic.2021.104759`, 2021/2022): **`cited_by_count=5`** (`W2922620979[5]`).
- **OpenCitations v2 (`HTTP 200`):**
  - `TOCL20` (`10.1145/3356043`): `6` citers (max years `2024, 2025, 2025, 2026`; all `6/6` `.tex`-scanned in Gate 2 `watch-1` `#1104` + full-text verified in `minc-lit` `#1117`).
  - `MFCS15` (`10.1007/978-3-662-48057-1_22`): `7` citers (max years `2017, 2018, 2019, 2020`).
  - `HH22` (`10.1016/j.ic.2021.104759`): `3` citers (max years `2023, 2024, 2025`).
- **HAL (`HTTP 200`):** `1504.06409` `0`, `"modal inclusion logic"` **`0`** (closes Gate 2 note).
- **HexagonMath (`HTTP 200`):** `1504.06409` `0`, `modal inclusion logic` `0`.
- **Zenodo (`HTTP 200`):** `1504.06409` `0`, `"modal inclusion logic"` `0`.
- **GitHub REST API (`HTTP 200`):** `search/repositories` `0`; `search/issues` `15` — **all `15/15` inspected**, all unrelated numeric `3356043` FPs (`OpenBLAS`, `pourfolio`, `camel`, `ats-app`, `investment-planner`, `hello`).
- **OEIS (`HTTP 200`):** `null`.
- **`search_web` (3 plain-keyword queries):** `"modal inclusion logic" "binary tree" "lax" NEXPTIME`, `"BinTreeMincLaxSAT" OR "FinBinTreeMincLaxSAT" OR "Satisfiability of Modal Inclusion Logic" "TOCL"`, `"modal inclusion logic" "binary trees" "lax semantics" 2020..2026` — zero prior resolutions reported.

*(Prior independent full-text checks: `watch-1` `#1104` closed `S2 ARXIV:1504.06409 16/16 next=None` + `OCv2 TOCL20 6/6`; `minc-lit` `#1117` PDFKit-extracted Hannula–Hella 2022 full 19-p. VoR PDF from `trepo.tuni.fi`, Martin Lück 2020 216-p. thesis, Aleksi Anttila 2025 261-p. thesis, and verified LU Hannover portal abstract matches `1504.06409v3` verbatim.)*

## 3. Non-Blocking Citation/Line Nits (from `#1117`) & Disclosed Residuals

- **Non-blocking nits noted (already flagged by `minc-lit` `#1117`, no edits made to `TARGET.md`):** `TARGET.md` L40/L44 says `"Hannula 2022"` rather than **Hannula & Hella (2022)**; exact `minc.tex` lines are binary-tree def `L1614`, `BinTreeMincstrictSAT` `L1617–1618`, Corollary `L1812–1814`, Conclusion `L1819–1824` (open sentence `L1824`).
- **Disclosed residuals:**
  - *ACM TOCL* `10.1145/3356043` VoR body PDF is paywalled/unread (LU Hannover portal abstract matches `1504.06409v3` verbatim).
  - **OpenAlex `filter=cites:`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; W-IDs `W2975393337[10]`, `W1901350436[14]`, `W2922620979[5]` flagged for `watch/quota.txt`).
  - **CrossRef (`HTTP 429`):** `TOCL20`, `MFCS15`, `HH22` (previously verified in `minc-lit` `#1117`).
  - **Semantic Scholar (`HTTP 429`):** `1504.06409`, `TOCL20`, `HH22` (mitigated by `watch-1` `S2 ARXIV:1504.06409 16/16 next=None` & `TOCL20 4/4 next=None`).
  - `DBLP` / Google Scholar not directly accessible.
