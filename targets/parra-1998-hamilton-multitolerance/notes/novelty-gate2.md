# Gate 2 Novelty Receipt — `gomo-1982-hamilton-tolerance` (Multitolerance `HC` & `HP`)

- **Timestamp (UTC):** `2026-12-14T08:58Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of `Hamiltonian Cycle` or `Hamiltonian Path` on **multitolerance graphs** [or split multitolerance graphs, or tolerance graphs] across untruncated `origin/main:RESULTS.md` [`11,081` lines] & `targets/` [`1,907`], `450` snapshots, `hexagonmath` [`3,884`], live `isitsolved`, **`Okidoki9903/unsolved-science`**, **ALL `4/4` `S2` + ALL `4/4` `OC` citers of `Giannopoulou–Mertzios` *SIDMA* 2016 (`10.1137/15m1039468`)** [incl. 2025 `arXiv:2506.17485v1`], `OC STACS15.354=0`, `OC 1412.1543=0`, `OC GolumbicTrenk04=5`, `ISGCI` (`graphclasses.org`), `tools/arxiv_fetch.py`, live zero-`429` `gh api`, and `8` web queries!)
- **Exact statement checked:** `Hamiltonian Cycle` and `Hamiltonian Path` on **multitolerance graphs** (with explicit polynomial-size rational representations in both the Parra 1998 / Golumbic–Trenk 2004 / Giannopoulou–Mertzios 2016 interval-and-tolerant-points model and the 2D shadow model). *(Note: **tolerance graphs** are explicitly left open by `PROOF.md`; Deogun–Steiner 1994 solves `cocomparability` $\supseteq$ `bounded tolerance` & `trapezoid`, which do NOT contain general multitolerance graphs!)*

## Bibliographic Catch for `TARGET.md` (fix before push!)

- `arXiv:1412.1543v2` / *SIDMA* **30**(1):429–460 (2016, `doi:10.1137/15m1039468`, prelim. *STACS 2015*, `LIPIcs.STACS.2015.354`) has **two authors**: **Archontia C. Giannopoulou & George B. Mertzios** (not sole author Mertzios as listed in `TARGET.md` L10!).

## Sources & Exact Queries Run (`2026-12-14T08:57Z–08:58Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`08:57Z`, `11,081` lines):** `multitolerance|tolerance graph|gomo|mertzios|1412\.1543|15m1039468|golumbic.*trenk` = `6` orthogonal hits (proof complexity, `1606.09000`, `1405.2424`); `hamilton.*trapezoid` = **`0`**; `origin/main:targets/` (`1,907`): `0` overlap.
2. **Local Snapshots & Feeds (`08:57Z–08:58Z`):** `450` snapshots: only Sweep 318/321 zero-result logs; `hexagonmath` (`3,884`): **`0`** hits; `isitsolved`: `"multitolerance"`, `"1412.1543"`, `"15m1039468"` = **`0`**, `"tolerance graph"` = `1` unrelated (`IIS-N-00003`).
3. **Exhaustive Forward Citation Graphs (`08:57Z–08:58Z`, `200 OK`!):**
   - `Giannopoulou–Mertzios` *SIDMA* 2016 (`10.1137/15m1039468`): **`OC=4/4`**, **`S2=4/4`** — ALL inspected (`2025` `arXiv:2506.17485v1` abstract read -> semitotal domination; `2020` paired-domination on DH; `2020` semitotal domination mim-width; `2017/2018` linear-time matching on cocomparability).
   - `OC STACS15.354` = **`0`**, `OC 1412.1543` = **`0`**, `OC Golumbic–Trenk 2004` (`10.1017/cbo9780511546846`) = `5` (all unrelated/non-Hamiltonian).
4. **`tools/arxiv_fetch.py` (`08:57Z`):** `multitolerance + (Hamiltonian|split|NP-complete)` = **`0`**; `tolerance graph + Hamilton` = `1` orthogonal (`1111.5391`); `trapezoid graph + Hamilton` = `1` orthogonal (`1710.07148`).
5. **Live Zero-`429` GitHub API (`08:57Z–08:58Z`):**
   - `Okidoki9903/unsolved-science`: `(multitolerance OR "tolerance graph")` `is:issue`/`is:pr` = `0`/`1` (closed `#1386` memoryless planning, orthogonal).
   - Global: `"multitolerance"` `0/0`, `"1412.1543"` `0/0`, `"15m1039468"` code = **`0`**, `open-goat`/`1337` = **`0/0`**, `"multitolerance hamilton"` code = `65` (top 10 all NLP/cora/dblp vocabulary lists).
6. **Live Web Search (`google_search`, `08:57Z–08:58Z`):** `8` queries (`multitolerance`, `tolerance`, `trapezoid`, `bitolerance`, `split multitolerance`, `10.1137/15m1039468`, `ISGCI`): **`0`** prior resolutions; `graphclasses.org/classes/problem_Hamiltonian_path.html` verbatim lists both **`multitolerance`** and **`tolerance`** under **`Unknown to ISGCI`**.

## Honest Coverage Gaps (re-check at Gate 3)

- `S2 ARXIV:1412.1543` returned `429` (`OC=0` live; journal DOI `10.1137/15m1039468` returned `4/4` on both `S2` and `OC`!); `S2 STACS15.354` = `404` (`OC=0`).
- CrossRef (`429`), OpenAlex shared-IP (`429`), and DBLP API (Anubis) were unavailable; Golumbic–Trenk (2004) monograph & Parra (1998) thesis/papers have incomplete `OC` coverage.
- `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
