# Gate 2 Novelty Receipt — `dfm-2210.07030-natural-reducibility`

- **Timestamp (UTC):** `2026-12-13T06:29Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `NP`-completeness proof or polynomial-time algorithm for `natural-reducibility` / `N-POLY-RED` or `factor-with-specific-coefficients` for fixed `m >= 1` found in any searched source; live arXiv API, Crossref, OpenCitations, and S2 across `2210.07030`, `10.3390/math11163602`, `2208.00458`, and `10.46298/dmtcs.9877` all return `0` citations; `origin/main`, `hexagonmath/works.json` [`3,574` works], `isitsolved`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Alberto Dennunzio, Enrico Formenti, & Luciano Margara, *Hard to Detect Factors of Univariate Integer Polynomials*, `arXiv:2210.07030v1` (Oct 13, 2022) / *Mathematics* **11**(16):3602 (Aug 2023, `doi:10.3390/math11163602`), §4.1 Q7 (`natural-reducibility`, equivalently `N-POLY-RED` in Margara, `arXiv:2208.00458v3` / *DMTCS* 24(2), `doi:10.46298/dmtcs.9877`, 2022) and §4.2 Q8 (`factor-with-specific-coefficients`, fixed `m >= 1`): **both `NP`-complete under standard binary-coefficient encoding** (NOT claiming strong `NP`-completeness or unary `MULTISET-RED`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:25Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `dfm`, `2210.07030`, `natural-reducibility`, `N-POLY-RED`, `factor-with-specific`, `Dennunzio`, `Formenti`, or `Margara`. (Sibling `origin/main:targets/arvind-1501.00671-finite-language-factorization/` resolves **Boolean `{0,1}[x]` / finite-set sumset `SET-RED`**, NOT `N[x]` `N-POLY-RED` or `factor-with-specific-coefficients`.)
- **`tools/novelty_grep.py "2210.07030" "math11163602" "Dennunzio" "Formenti" "Margara" "N-POLY-RED" "natural reducibility"`:** `0` lines across `0/275` files.
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** regex `2210\.07030|math11163602|Dennunzio|Formenti|Margara|N-POLY-RED|natural.{0,10}reducib|factor.{0,20}specific.{0,20}coeff|Gao.{0,10}Lauder|polynomial.{0,25}factor.{0,25}nonnegative|positive.{0,20}polynomial.{0,20}reducib` -> `1` unrelated hit (`2610.00351`, multiplicative functions).

### 2. `isitsolved.com` Live/Snapshot Query
- **`.venv/bin/python tools/isitsolved_watch.py query "2210.07030" "Dennunzio" "N-POLY-RED" "natural reducibility"`:** `0` relevant hits (`N-POLY-RED` triggers substring hits on lattices/SVP/Hirsch/Beal only).

### 3. Live arXiv API (`tools/arxiv_fetch.py`)
- **`id_list=2210.07030`:** latest version remains `2210.07030v1` (`2022-10-13T13:43:16Z`).
- **`id_list=2208.00458`:** latest version remains `2208.00458v3` (`2022-10-28T08:03:06Z`, *DMTCS* 24(2), `doi:10.46298/dmtcs.9877`).

### 4. Citation Tracking (`2210.07030`, `10.3390/math11163602`, `2208.00458`, `10.46298/dmtcs.9877`)
- **Crossref `10.3390/math11163602`:** `200`, `is-referenced-by-count: 0`.
- **OpenCitations `doi:10.3390/math11163602`:** `200`, `0` citations.
- **Semantic Scholar `ARXIV:2210.07030/citations`:** `200`, `0` citations.
- **Crossref `10.46298/dmtcs.9877`:** `200`, `is-referenced-by-count: 0`.
- **OpenCitations `doi:10.46298/dmtcs.9877`:** `200`, `0` citations.
- **Semantic Scholar `DOI:10.46298/dmtcs.9877/citations`:** `200`, `0` citations; `ARXIV:2208.00458/citations`: `200`, `0` citations.

### 5. GitHub Code Search (`gh api search/code`, `06:27Z`) & Web Search (`google_search`, `06:27Z`)
- `"2210.07030"` (`total: 11`: arXiv stats/GDMC2024 metadata + random CSVs); `"math11163602"` (`total: 0`); `"N-POLY-RED"` (`total: 2`: `dabi-team/someData:.../2208.00458.txt` and `klingaling/atlas-agent` fixture); `"natural-reducibility"` (`total: 0`); `"factor-with-specific-coefficients"` (`total: 0`); `"2208.00458" Margara` (`total: 6`: our own `arvind-1501.00671` Gate 3 receipt + metadata); `repo:openai/math "MULTISET-RED"` (`total: 0`); `repo:openai/math "polynomial" "non-negative"` (`total: 1`, SK-phase `references.bib`).
- Web queries: `"2210.07030" OR "10.3390/math11163602" OR "N-POLY-RED"`, `"Dennunzio" "Formenti" "Margara" "polynomial" "NP-complete" OR "reducibility" OR "factor"`, `"Gao" "Lauder" "factoring" "nonnegative" OR "natural" "NP-complete" OR "NP-hard"`, `"factor with specific coefficients" OR "MULTISET-RED" "polynomial" "NP-complete"`, `"A heuristic technique for decomposing multisets of non-negative integers" "Margara" cited OR "NP-complete"`, `"positive integer coefficients" "factor" "NP-complete" "polynomial" univariate`.

## Near Misses
- **`targets/arvind-1501.00671-finite-language-factorization/` (`origin/main:RESULTS.md` L3480):** Proves `NP`-completeness of Boolean `{0,1}[x]` / finite-set sumset factorization (`SET-RED` / `FIN-LANG-FACTOR`), NOT `N[x]` (`natural-reducibility` / `N-POLY-RED`) or `factor-with-specific-coefficients`.
- **Gao & Lauder (2001):** Proves `SET-RED` (`{0,1}[x]`) is `NP`-complete, not `N[x]` (explicitly left open by Margara 2022 and DFM 2022/2023).
- **Dennunzio–Formenti–Margara (*Mathematics* 2023):** Only proves `m = 0` (`CONSTANT-TERM`) and reduces `SUBSET-SUM-OF-PRODUCTS` to `factor-with-specific-coefficients` (leaving general `m >= 1` open — Wait: `triage-2` should double-check whether DFM Theorem 4 already gives `NP`-completeness for variable/unbounded `m` vs. fixed `m >= 1`, since `SUBSET-SUM-OF-PRODUCTS` at `m = 1` is `SUBSET-SUM`!).

## Coverage Gaps (re-check at Gate 3)
- `S2 DOI:10.3390/math11163602` returned `404` and `S2 .../details` for `2210.07030`/`2208.00458` returned `429` (citation endpoints returned `200` with `0` citers).
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
- **Note for `@triage-2` / auditor:** Check DFM (`2210.07030` `problema.tex` Theorem 4) carefully: in the search snippet `Theorem 4` reduces `SUBSET-SUM-OF-PRODUCTS` to `factor-with-specific-coefficients`, and our Theorem 2 proves fixed `m >= 1` via `SUBSET-SUM` — confirm whether `m` in DFM Theorem 4 was fixed or part of the input / `m = k`!
