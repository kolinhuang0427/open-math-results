# Novelty Gate 3 — `spitters-lmcs2005-left-not-right-ap` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:21:34Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-2`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3` [`notes/novelty-gate2-watch-3.md`], blind Pro audit `audit-2` [`AUDIT.md`, `PASS` `#1679`])
- **Verdict:** **PASS** (`0` prior constructive proofs or Brouwerian/`LPO` counterexamples found; **Oct. 2026 survey `arXiv:2603.17618v2` [Inoué] independently re-scanned via `PDFKit` and confirms Question 7.2 unresolved**; closed Gate 2's `Crossref 429` residual with `cited_by=0`)

## 1. Citation Graph & Fresh `arXiv:2603.17618v2` Verification

- **`Crossref` (`10.2168/LMCS-1(3:3)2005`):** `HTTP 200`, `is-referenced-by-count: 0` (**closed G2's `CR 429` residual**).
- **`OpenCitations v2` (`doi:10.2168/LMCS-1(3:3)2005`):** `HTTP 200`, `0` citations.
- **`Semantic Scholar` (`DOI:10.2168/LMCS-1(3:3)2005`):** `HTTP 429` (stopped immediately without retrying; G2 obtained `5/5` on both `ARXIV:cs/0512009` and `DOI:10.2168/LMCS-1(3:3)2005`, incl. `arXiv:0808.2705` Coquand–Spitters PDFKit-scanned clean).
- **`OpenAlex`:** skipped (`HTTP 429` encountered minutes earlier on `benabbas-fsttcs2011.41`).
- **Fresh PDFKit scan of `arXiv:2603.17618v2` (Takao Inoué, Oct. 2026, *Constructive Peter–Weyl Theory: What Is Known and What Remains Open*, 514,080 B, 95,409 chars):** confirms verbatim on pp. 9 & 12 (*Question 7.2: Historical question: left versus right almost periodicity*) that the exact question from Spitters (2005) `[19]` (Loomis Lemma 41B, uniform finite-cover total boundedness) had no identified proof or counterexample in their dated search.

## 2. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "0512009"` → `{}`; `query "Spitters"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 2` (`arxiv-2603.17618` `solved: False, state: held`; `mo-362013` aperiodic disk packings — unrelated).
- **`hexagonmath.org`:** `HTTP 200`, `total: 5` (all unrelated: fourfold AP invariant equations, Furstenberg correspondence, defocusing cubic NLS, Cramér mean-square, Cáceres prime function).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Spitters" "almost periodic"`).
- **`Zenodo`:** `HTTP 200`, `268,230` broad unquoted tokenization hits (top 8 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-math hits.
- **`DataCite`:** read timeout (`20s`) on `query=0512009` (G2 already ran 3 `DataCite` queries = `0`).
- **`arXiv API`:** `HTTP 200`, `20` entries (`cs/0512009v3` self, `2603.17618v2` scanned above, 18 unrelated PDE/harmonic-analysis/quasicrystal papers).
- **`GitHub`:** repos `0`; issues `5` (all unrelated software noise).
- **`tools/novelty_grep.py`:** `"0512009" "Spitters" "LMCS-1(3:3)" "left almost periodic" "Loomis"` → `6` lines across `2/672` files (all Loomis–Whitney convex-body geometry — unrelated).
- **`search_web` (4 queries):** `"left almost periodic" "right almost periodic" "constructive" OR "LPO" OR "Brouwerian" OR "Spitters"`, `"Spitters" "Almost periodic functions, constructively" "Loomis" OR "41B" OR "right"`, `"2603.17618" OR "Inoué" "almost periodic" "Spitters"`, `"almost periodic" "free group" "LPO" OR "omniscience" OR "totally bounded" "constructive"` → `0` prior resolutions found.

## 3. Disclosed Residuals

- **`S2` `HTTP 429`** (stopped immediately; G2 had `5/5`) and **`OpenAlex` skipped** (recent `429` cooldown).
- **`DataCite` timeout** on `0512009` (G2 got `0` across 3 `DataCite` queries).
- G2 residuals retained: `S2` Radboud Repository stubs (`CorpusId:294625459` / `294585368`) and `CorpusId:123977175` (likely `0808.2705` variant); broad `Zenodo` count (`268,230`).
