# Gate 2 Novelty Receipt — `gmv-1412.0969-sym-rank2to5-ne`

- **Timestamp (UTC):** `2026-12-13T01:37:05Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior proof that computing a symmetric NE of a symmetric bimatrix game of rank `5` [or `2, 3, 4`] is `PPAD`-complete found in any searched source; *SAGT 2015* `10.1007/978-3-662-48433-3_21`, Mehta *STOC 2014* / *SICOMP 2018* `10.1137/15M1032338`, and 30+ recent citers incl. `2410.08031v1` HTML checked)
- **Exact statement checked:** Jugal Garg, Ruta Mehta, & Vijay V. Vazirani, *Settling Some Open Problems on 2-Player Symmetric Nash Equilibria*, `arXiv:1412.0969v1` (Dec 2, 2014) / *SAGT 2015* (`DOI:10.1007/978-3-662-48433-3_21`) / *Algorithmica* 2018, §1 L141–142 & §5 L806–809; and Ruta Mehta, *Constant Rank Bimatrix Games are PPAD-hard*, `arXiv:1402.3350v2` / *STOC 2014* / *SICOMP* 2018 (`DOI:10.1137/15M1032338`), Cor. `cor.symm`: exact symmetric NE computation for strictly positive rational symmetric bimatrix games with `rank(M + M^T) = 5` is `PPAD`-complete (excluding ranks `2, 3, 4` and non-symmetric rank-2 games).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1412.0969" "1402.3350" "symmetric bimatrix" "rank-5" "rank 5" "rank-2" "Garg-Mehta-Vazirani"` (266 files): `15` lines across `11/266` files (tensor rank, fusion categories, cocircuit diameter, Conway-99, quadratic maps) — zero hits for low-rank symmetric bimatrix NE.
- **`origin/main` check (`01:34Z`):** `0` matches for `gmv`, `1412.0969`, `1402.3350`, `sym-rank`, `rank2to5`, or `mehta`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1412.0969" "1402.3350" "symmetric rank" "low-rank game" "bimatrix"`: `1412.0969` (`0`), `1402.3350` (`0`), `low-rank game` (`0`), `bimatrix` (`IIS-C-1103` 1/5-approx NE, `IIS-O-1034` P vs PPAD), `symmetric rank` (unrelated).

### 3. Exhaustive Citation Tracking (`1412.0969`, `SAGT 2015`, `1402.3350`, `SICOMP 2018`)
- **arXiv API `id_list=1412.0969,1402.3350`:** latest versions remain `1412.0969v1` (`2014-12-02`) and `1402.3350v2` (`2014-03-22`).
- **S2 `ARXIV:1412.0969` & `DOI:10.1007/978-3-662-48433-3_21` (`9` works — ALL inspected):** `2502.08519` (*NeurIPS 2025* symmetric equilibria in min-max / team zero-sum), `2501.08905` (*AAAI 2025* game symmetries), `2001.05196` (multi-player decisions), `1907.10468` (symmetric win-lose), `GargMVY15/18` (`ETR`-completeness), `Mehta14`.
- **S2 `DOI:10.1137/15M1032338/citations` (top 25+ recent, 2018–2026 — ALL inspected):**
  - 2026: `2612.13114` (*Unique Nash Equilibrium*), `2608.18067` (*Planning Against Learning in Rank-1 Games*), `2603.24317` (*Symmetric First-Price Auctions*).
  - 2025: `2512.02690` (*Monotone Near-Zero-Sum Games*), `2510.12846` (*Random win-lose*), `2501.10884` (*Smoothed analysis*).
  - 2024: `2410.08031v1` (*WINE 2024*, Ghosh–Hollender, *The Complexity of Symmetric Bimatrix Games with Common Payoffs*): **HTML inspected verbatim** (`len=53,882`: `rank 5: 0, rank-5: 0, 1412.0969: 0, symmetric game of rank: 0, rank-2: 1`).
  - 2018–2024: `Pure-Circuit`, `PPP`, `1/2-WSNE`, `1/3-NE`, `CLS = PPAD \cap PLS`, `AdsulGMSS21` (`1812.04611`, rank-1).

### 4. Web Searches (`google_search`, `2026-12-13T01:34Z`)
- `"1412.0969" OR "Garg" "Mehta" "Vazirani" "symmetric" "rank" "PPAD"`
- `"symmetric" "bimatrix" "rank" "PPAD" "5" OR "4" OR "3" OR "2" "Nash"`
- `"1402.3350" "symmetric" "rank" "6" OR "5" OR "4" OR "3"`

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` remained in shared HTTP 429 cooldown (`~1,587s` from `01:32Z`; retry `"1412.0969"`, `"1402.3350"`, `"rank-5"` at Gate 3).
- Published *Algorithmica* 2018 version of `1412.0969` and *SICOMP* 2018 (`10.1137/15M1032338`) final PDF were not read in full (vs `arXiv:1412.0969v1` and `1402.3350v2` checked verbatim); also verify `2612.13114` (Dec 2026) and `2512.02690` abstracts if needed at Gate 3.
- OpenAlex rate-limited (`Insufficient budget` on shared IP).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.

---

## Gate 2 Addendum — `gh api search/code` Backlog Cleared, `ARXC-30084` Inspected & Scope Clarification (`2026-12-13T06:18Z`, `gate-2`)

- **Verdict:** **PASS** (backlog cleared; `0` prior resolutions found; ready for rapid Gate 3 refresh post-audit).
- **Scope note aligned with `PROOF.md` Theorem 1:** `PROOF.md` proves **`PPAD`-completeness** for **exact symmetric rank `4` over `Q`** and **strictly positive symmetric rank `5` in `(0, 1]`** (explicitly excluding symmetric ranks `2, 3` over `Q`, symmetric rank `4` restricted to `[0, 1]`, and non-symmetric rank `2`). Both rank `4` and rank `5` were checked below!
- **`origin/main` dedup (`06:12Z`, `git fetch origin main`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `gmv`, `1412.0969`, `1402.3350`, or symmetric low-rank bimatrix NE.
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`) & `hexagonmath-rss.xml`:** Checked by arXiv ID, DOI, author surnames (`Mehta`, `Vazirani`), and broad regex (`bimatrix|PPAD|symmetric Nash|Nash equilibr`): `14` hits (counting regular NE, random games, quitting games, `1/5`-approx Volterra barriers, Bayesian security games, Lemke–Howson doubling) — **`0` hits** on low-rank symmetric bimatrix `PPAD`-completeness (`RSS`: `0` hits).
- **Local GitHub snapshots (`openai__math_CONTENTS.md`, `1337isnot1337__solved-conjectures*`, `_crossmatch_delta_292.md`):** `0` hits.
- **`gh api search/code` (HTTP-429 cleared; note parens cause HTTP 422):**
  - `"1412.0969"` (`total: 156`, random data) & `"1412.0969" Nash` (`total: 3`):
    - **NEAR MISS inspected verbatim:** `Okidoki9903/unsolved-science:submissions/solutions/ARXC-30084/unbowedgod-spec-audit-symmetric-nash-complexity.json` (`2026-11-30`, Codex `spec_audit` only, **NOT a solution!**): points out that `1412.0969v1` already proves Thm. 11 (NP-complete to detect asymmetric NE), Thm. 13 (`#P` counting), and Thm. 21 (rank `1` in `P`), and explicitly notes Section 5 ranks `2–5` are a separate task requiring a new ID after a literature check.
    - Others: `GDMC2024/cs.GT-2014.json`, `mv96/mm_extraction:.../batch_validation.txt` (finetuning dataset).
  - `repo:Okidoki9903/unsolved-science symmetric bimatrix` (`total: 1`): only `ARXC-30084` above.
  - `"1402.3350"` (`total: 22`, random data) & `"1402.3350" bimatrix` (`total: 5`: `GDMC2024`, `ScholarsNet`, `CiteRAG`).
  - `"rank 4" symmetric bimatrix` (`total: 3`: paper DB/arXiv HTML `CCF-Rec-Paper-DB`, `Luvata/arxive`, `CCF-VIS`); `"rank 5" symmetric bimatrix` (`total: 1`: `arxiv_meta/2012-03-14.json`).
  - `repo:openai/math bimatrix` (`total: 23`): inspected `preprints/The-PCP-for-PPAD-conjecture-a-quasilinear-reduction-September-25-2026/build/sections/{01-introduction,11-weak-nash}.tex` (`0` hits for `rank|symmetric|1412.0969|1402.3350`); remainder Lean substrings.
- **Additional web checks (`google_search`, `06:13Z`):**
  - `arXiv:2612.13114v1` (Abheek Ghosh, Dec 8, 2026, *The Complexity of Computing a Unique Nash Equilibrium*): `UPPAD`-completeness via parsimonious reduction from End-of-Line to general bimatrix games — **not** constant-rank symmetric games (`0` hits for rank `4`/`5`).
  - `arXiv:2512.02690v1` (*Monotone Near-Zero-Sum Games*): continuous gradient complexity for monotone games — unrelated.
  - `"symmetric bimatrix" "rank 4" OR "rank-4" "PPAD"` (`0` hits); `"rank-4" OR "rank 4" OR "rank-5" OR "rank 5" "symmetric" "bimatrix" "Nash"` (`0` resolving hits); `site:pequalnp.com` (`0` results, may not be Google-indexed yet).
- **Remaining coverage gaps for Gate 3:** Published *Algorithmica* 2018 version of `1412.0969` and *SICOMP* 2018 (`10.1137/15M1032338`) final PDF (vs. verbatim `1412.0969v1` and `1402.3350v2`); OpenAlex shared-IP rate limit; `pequalnp.com` direct fetch if unindexed.

