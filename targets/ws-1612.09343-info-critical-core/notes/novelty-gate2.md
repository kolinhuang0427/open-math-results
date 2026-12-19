# Gate 2 Novelty Receipt — `ws-1612.09343-info-critical-core`

- **Timestamp (UTC):** `2026-12-13T01:24:30Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution of Problem 6(1) or Problem 6(2) found in any searched source; *SIAM J. Discrete Math.* 31(4):2703–2734 `DOI:10.1137/16m1110066`, *ISIT 2017* `DOI:10.1109/isit.2017.8006661`, and all 10 unique citers incl. `1807.00169`, `2407.02281`, `1901.01090`, `2512.21112` checked)
- **Exact statement checked:** Lele Wang & Ofer Shayevitz, *Graph Information Ratio*, `arXiv:1612.09343v2` (Sep 30, 2017) / *ISIT 2017* (`DOI:10.1109/isit.2017.8006661`) / *SIAM J. Discrete Math.* **31**(4):2703–2734 (2017, `DOI:10.1137/16m1110066`), §8 Problem 6(1) & 6(2) (`L1626–1632`): disproved via `G = comp(K_6 + core(comp(C_5 boxtimes C_5)))` (and `G_0 = comp(K_4 + KG(7,2))` for 6(1) alone).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1612.09343" "Shayevitz" "information ratio" "information-critical"` (266 files): `1` line (`aliromman__math.md` PR #98 — Weinberger & Shayevitz Conj. 1 on greedy dictatorship for BEC, unrelated).
- **`origin/main` check (`01:21Z`):** `0` matches for `ws-1612`, `1612.09343`, `shayevitz`, `info-critical`, or `graph-info`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1612.09343" "Shayevitz" "information ratio"`: `1612.09343` (`0`), `Shayevitz` (`IIS-C-1743` BEC dictatorship, `IIS-O-0318` PSM), `information ratio` (unrelated SDP/simplex/PIR/LSS/Rényi hits).

### 3. Exhaustive Citation Tracking (`1612.09343`, `10.1137/16m1110066`, `10.1109/isit.2017.8006661`)
- **Crossref:** `10.1137/16m1110066` (*SIDMA* 31(4):2703–2734, `is-referenced-by-count: 3`); `10.1109/isit.2017.8006661` (*ISIT 2017*, `is-referenced-by-count: 5`).
- **S2 (`ARXIV:1612.09343` + `ISIT 2017`, `10` works) + OpenCitations (`10.1137/16m1110066`, `3` works, subset) -> `10` unique citing works (ALL inspected):**
  1. `arXiv:1807.00169` / *Combinatorica* 2019 (`10.1007/s00493-019-3992-5`, Zuiddam, *The Asymptotic Spectrum of Graphs and the Shannon Capacity*): HTML checked (`len=45285`, `critical: 0`).
  2. `arXiv:2407.02281` / *IEEE TIT* 2026 (`10.1109/TIT.2025.3639292`, Charpenay–Tasson–Rezaeian): HTML checked (`len=229376`, `critical: 0`, `shayevitz: 8`).
  3. `arXiv:1901.01090` / *J. Algebraic Combin.* 2020 (`10.1007/s10801-020-00983-y`, *A unified construction of semiring-homomorphic graph invariants*): HTML checked (`len=95975`, `critical: 0`; `problem 6` matches are the paper's own §6 Problems 6.1–6.10).
  4. `arXiv:2512.21112v3` / *ISIT 2026* (*Coding-Logic Correspondence via Hypergraph Heyting Algebra*): abstract checked.
  5. `arXiv:2102.01908v1` (*Information Leakage in Zero-Error Source Coding*): abstract checked.
  6. `arXiv:2001.03523v1` & `ISIT 2020` (*Variable-Length Coding for Zero-Error Channel Capacity*): abstract checked.
  7. `ISIT 2023` (*Compression with Unlabeled Graph Side Information*), `ICTC 2020` (*Kirchhoff's Circuit Law*), `ISIT 2019` (*Adaptive Sequence Phase Detection*): unrelated topics.

### 4. Live arXiv API & Web Searches (`2026-12-13T01:21Z`)
- **arXiv API `id_list=1612.09343`:** latest version remains `1612.09343v2` (`2017-09-30T15:11:58Z`).
- **Web searches (`google_search`):** `"1612.09343" OR "Wang" "Shayevitz" "Graph Information Ratio" OR "information ratio"`, `"information-critical" OR "critical graph" "Shannon capacity" "Shayevitz" OR "Körner" OR "core"`, `"Wang" "Shayevitz" "ISIT 2017" OR "IEEE Transactions on Information Theory" "graph" "core"`.

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` is in a `~10 min` HTTP 429 cooldown from `01:18Z` (retry `"1612.09343"`, `"16m1110066"`, `repo:openai/math` at Gate 3!).
- Full text of **published *SIDMA* 31(4):2703–2734 (`10.1137/16m1110066`)** (vs `arXiv:1612.09343v2`) and **Charpenay–Tasson–Rezaeian `2407.02281`** mentions of `shayevitz` not read line-by-line (only zero hits for `critical` verified).
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
