# Gate 3 Novelty Receipt — `kp-2018-fg-le1`

- **Timestamp (UTC):** `2026-12-14T07:05Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-1` `#1546` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T06:52Z`]: **`0` prior resolutions** of `EGRES TR-18-07` / `arXiv:1806.03426v1` **Open Problem 4** [`f(v)g(v) <= 1`] or **Open Problem 2** [`f(v)+g(v) <= 2`] — completing all `4/4` open problems of `EGRES TR-18-07` alongside Reports `#391` and `#392`!)
- **Exact statement checked:** Zoltán Király & Dömötör Pálvölgyi, *Acyclic orientations with degree constraints*, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), p. 2 Problem 2 & p. 7 **Open Problem 4** (*"Is Problem 2 in P for the special case $f(v)g(v) \le 1$ for all $v \in V$?"*) and **Open Problem 2** (*"Is Problem 2 in P for the special case $f(v) + g(v) \le 2$ for all $v \in V$?"*). Resolved in deterministic $O(|V|+|E|)$ decision / $O(|V|^2(|V|+|E|))$ constructive time on finite loopless multigraphs (connected or disconnected). *(Open Problem 1 in `#392`, Open Problem 3 in `#391`, `fg <= 2`, and directed-graph analogues explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-14T07:04Z–07:05Z`, delta since Gate 2 `06:52Z`)

1. **Untruncated `origin/main:RESULTS.md` (`git fetch origin main`, `07:04Z`):** only hits for `fg-le1|f(v)g(v)|f(v)+g(v)<=2|1806.03426` are our own pushed companions Report `#391` (`L10969–10978`, `kp-2018-fplusg-le3`) and Report `#392` (`L10982–10993`, `kiraly-2009-12-acyclic-orient`), both explicitly excluding **OP2 & OP4**. `0` external/prior collisions.
2. **Citation Graphs (`OC` live `200 OK`, `07:04Z`):** `10.48550/arXiv.1806.03426` = **`0`**, `10.48550/arXiv.2509.05245` = **`0`**, `10.4230/LIPIcs.IPEC.2023.19` = **`0`** (zero delta since Gate 2). All `4/4` forward citers of `1806.03426` remain full-text scanned and verified orthogonal (`2509.05245.pdf` `pdftotext`, `2509.06182v2` TeX, `2608.30203v1` TeX, `IPEC 2023.19` PDF `#1502` + `S2=8/8` orthogonal `#1491`).
3. **Live `isitsolved` API (`07:04Z`, `EXIT=0`):** `1806.03426` = **`0`**, `egres-18-07` = **`0`**.
4. **Zero-`429` Live GitHub API (`gh api`, `07:04Z`):** `"1806.03426"` `is:issue`/`is:pr` = **`0/0`**, `"2509.05245"` `is:issue`/`is:pr` = **`0/0`**, `"f(v)+g(v)" "2" acyclic` (code) = **`0`**, `"f(v)g(v)" "1"` (code) = `72` (top 5: spectral graph theory notes, compchem notebook, automatic differentiation, etc. — generic noise; Gate 2 `"f(v)g(v)" acyclic` = `2` unrelated, `open-goat`/`1337` `"f(v)g(v)"` = `0/0`).
5. **Fresh Live Web Search (`google_search`, `07:04Z`):** `"f(v)g(v)" "1" "acyclic" "orientation" 2024..2026` = **`0`**, `"f(v) + g(v)" "2" "acyclic orientation" 2024..2026` = **`0`**.
6. **Prior Gate 2 Baseline (`2026-12-14T06:52Z`, `13` min prior):** `422` local snapshots (post-Sweep-317 `#1512`), `hexagonmath` (`3,846` works, `0` relevant), `tools/arxiv_fetch.py` (`2504.20935, 2607.15260, 2507.22388` orthogonal), `egres-18-07` `Problem {2,4}` code = `0/0`, `7` web queries = `0`.

## Honest Coverage Gaps

- `S2 ARXIV:1806.03426` returned `429` at `07:04Z` (already verified `4/4` in `#1419`/`#1420` + live `OC=0` + all `4/4` citers full-text scanned + `IPEC 2023.19` `S2=8/8` + `2509.05245` `S2=0`).
- CrossRef (`429`) and OpenAlex shared-IP daily quota (`429`) were unavailable.
- `f(v)g(v) "1"` code hits beyond top-5 (`72` generic), `pequalnp.com` SPA internals (`open-goat` API `0/0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
