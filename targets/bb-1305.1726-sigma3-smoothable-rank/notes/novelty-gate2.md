# Gate 2 Novelty Receipt — `bb-1305.1726-sigma3-smoothable-rank`

- **Timestamp (UTC):** `2026-12-13T06:38Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior negative answer to Buczyńska–Buczyński's Question on a universal bound on `sr_X(p)` for `p in sigma_3(X)` found in any searched source; live arXiv API confirms `1305.1726v2`, Crossref `22` / OpenCitations `19` / S2 **`31` citers** ALL inspected by title + HTML scans of `10` high-risk citers + `2` extra context inspections + `2611.34844`/`2610.18346` + `hexagonmath/works.json` [`3,574` works] + `origin/main` + `gh api search/code` all checked)
- **Exact statement checked:** Weronika Buczyńska & Jarosław Buczyński, *On differences between the border rank and the smoothable rank of a polynomial*, `arXiv:1305.1726v2` / *Glasgow Math. J.* **57**(2):401–413 (2015, `doi:10.1017/S0017089514000378`), §2.3 L332–336: **"Is there a universal bound on `sr_X(p)` for points `p in sigma_3(X)`?"** — answered **NO** (even for smooth, irreducible, nondegenerate rational curves `X subset P^{3m+2}` over any algebraically closed field of char `0`, `sr_X(p) = cr_X(p) >= m + 1`).

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- **`git fetch origin main` (`06:35Z`):** `0` hits for `1305.1726`, `smoothable`, or `sigma3` (`origin/main:targets/buczynski-2610.34517-conj6.4` is parked/unrelated; `atkinson-1980-max-rank-4x4x4-c` only cites `2611.34052v1`).
- **`tools/novelty_grep.py "1305.1726" "S0017089514000378" "smoothable rank" "cactus rank" "sigma_3"`:** `1` unrelated hit (`Mod(Sigma_4)`).
- **`watch/snapshots/hexagonmath/works.json` (`3,574` works, updated `2026-12-13T06:11Z`):** `1` hit (`2612.00669`, *Minimal Apolar Schemes Have Unbounded Regularity: Negative Answers to the Bernardi–Oneto–Taufer (2024) Questions*) — abstract inspected verbatim: deals with **regularity** of cactus-rank schemes, NOT unbounded `sr_X(p)` on `sigma_3(X)`.

### 2. `isitsolved.com` & Live arXiv API
- **`tools/isitsolved_watch.py query "1305.1726" "smoothable rank" "cactus rank"`:** `0` hits on all 3.
- **`tools/arxiv_fetch.py query --id-list 1305.1726`:** latest version remains `1305.1726v2` (`2014-03-06T08:02:49Z`).

### 3. Exhaustive Citation Tracking (`10.1017/S0017089514000378` & `ARXIV:1305.1726`)
- **Crossref `10.1017/S0017089514000378`:** `200`, `is-referenced-by-count: 22`.
- **OpenCitations `doi:10.1017/S0017089514000378`:** `200`, `19` works (covered by S2 list).
- **Semantic Scholar `DOI:10.1017/S0017089514000378/citations` (`status=200`, `31` works — ALL titles inspected):**
  - **HTML scanned (`10` highest-risk papers):** `2610.21544`, `2606.23814`, `2604.24879`, `2408.02754`, `2401.07631`, `2007.16203`, `1703.02770`, `1601.06211`, `1406.5145`, `2310.19625`: **ALL `10` gave `0` hits** for `universal bound`, `sigma_3`, and `unbounded`!
  - Context checked verbatim in `2408.02754` (`arbitrarily large` refers to Coppersmith–Winograd tensors) and `1406.5145` (cites `1305.1726` solely for the `br=5, sr=6` cubic example).
  - Remaining 21 titles (VSP, minimal border rank, Comon's conjecture, Strassen additivity, homotopy continuation, Polish thesis on limits of saturated ideals, etc.): none resolve `sr_X(p)` unboundedness on `sigma_3(X)`.

### 4. GitHub Code Search (`gh api search/code`, `06:36Z`) & Web Search (`google_search`, `06:35Z`)
- `"1305.1726"` (`total: 116`, random numeric CSVs/bounding boxes); `"S0017089514000378"` (`total: 3`: bibs of `2610.21544`, `2610.18346` [CI Waring rank, arXiv checked], `2611.34844` [Quot schemes, arXiv checked]); `"smoothable rank" "sigma_3"` (`total: 1`: `cross-theory-formal-database` `187199`, inspected = Carl Tipler *Stable Toric Sheaves*); `"smoothable rank" "universal bound"` (`total: 0`); `repo:openai/math "smoothable rank"` (`total: 0`).
- Web queries: `"1305.1726" OR "Buczyńska" "Buczyński" "smoothable rank" "sigma_3" OR "secant"`, `"smoothable rank" "cactus rank" "universal bound" OR "unbounded" "secant"`, `"10.1017/S0017089514000378" OR "Glasgow Math" "Buczyńska" "Buczyński" "smoothable rank"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1305.1726/citations` returned HTTP `429` (covered via `S2 DOI:10.1017/S0017089514000378/citations` = `31` works + Crossref `22` + OpenCitations `19`).
- Non-arXiv Polish thesis (*Granice nasyconych ideałów punktów*, 2021) and paywalled *GMJ* 2015 final PDF (vs. verbatim `arXiv:1305.1726v2`) were not read cover-to-cover.
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
