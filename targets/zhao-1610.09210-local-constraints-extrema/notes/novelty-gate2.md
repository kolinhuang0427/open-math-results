# Gate 2 Novelty Receipt — `zhao-1610.09210-local-constraints-extrema`

- **Timestamp (UTC):** `2026-12-13T06:41Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior disproof or proof of Yufei Zhao's Conjecture 9.6 *"Local constraints imply bounded extrema"* found in any searched source; live arXiv API confirms `1610.09210v2` / `doi:10.4169/amer.math.monthly.124.9.827`, Crossref `25` / OpenCitations `32` / ALL **`47` S2 citers** inspected by title + HTML scans of `9` high-risk citers, `origin/main`, `hexagonmath/works.json` [`3,574` works], `isitsolved`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Yufei Zhao, *Extremal regular graphs: independent sets and graph homomorphisms*, `arXiv:1610.09210v2` (Apr 10, 2017; *Amer. Math. Monthly* **124**(9):827–843, 2017, `doi:10.4169/amer.math.monthly.124.9.827`), §9 Conjecture 9.6 (`extremal_regular.tex` L1264–1269): **"Local constraints imply bounded extrema"** — **disproved** at `d = 3` (explicit finite forbidden list `F` of simple graphs where `inf i(G)^{1/v(G)}` over `G_3(F)` is never attained, via neutral-tag aperiodic Wang tiles + reflection positivity).

## Sources & Exact Queries Run

1. **`origin/main` dedup (`06:37Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1610.09210`, `zhao`, or `local constraints imply`.
2. **`hexagonmath/works.json` (`3,574` works, `06:11Z`):** `0` hits for `1610\.09210|Yufei Zhao|local constraints.{0,20}extrema|independent sets.{0,20}regular graph`.
3. **`isitsolved_watch.py` (`06:38Z`):** `1610.09210` (`counts={}`); `local constraints imply` returns unrelated Beal/superpermutation/Erdős-311 hits only.
4. **Live arXiv API (`06:37Z`):** `1610.09210v2` (`2017-04-10T00:42:54Z`, `doi:10.4169/amer.math.monthly.124.9.827`) remains latest version.
5. **Exhaustive Citation Tracking (`1610.09210` & `10.4169/amer.math.monthly.124.9.827`):**
   - **Crossref `10.4169/amer.math.monthly.124.9.827`:** `200`, `is-referenced-by-count: 25`; **OpenCitations:** `200`, `32` works.
   - **Semantic Scholar `ARXIV:1610.09210/citations` (`status=200`, `47` works — ALL titles inspected):**
     - **HTML scanned (`9` highest-risk papers):** `2610.32527`, `2608.17920`, `2604.01717`, `2512.23828`, `2510.18770`, `2311.05542` (*Counterexamples to conjectures on the occupancy fraction of graphs*), `1612.01295`, `1611.01474` (*Counting independent sets in cubic graphs of given girth*), `1610.05714`: **ALL `9` gave `0` hits** for `bounded extrema`, `aperiodic`, and `Wang tile`!
     - Context checked verbatim in `1611.01474` (`local constraint: 3`): confirms Zhao's conjecture only for cubic graphs of fixed girth (`g >= 5, 6`), does not disprove the general finite-forbidden-list conjecture.
     - Remaining 38 titles (occupancy/variance fractions, Hoffman–London trees, dissociation sets, Lorentzian polynomials, Ising thresholds, diagonal Ramsey, upper matching conjecture, reverse Sidorenko, regular hypergraphs, Gibbs measures, etc.): none disprove Conjecture 9.6.
6. **GitHub Code Search (`gh api search/code`, `06:38Z`):** `"1610.09210" Zhao` (`2`: Zhao's CV & Alibaba 2024 competition paper archive); `"local constraints imply bounded extrema"` (`0`).
7. **Web Search (`google_search`, `06:37Z`):** `"1610.09210" OR "Yufei Zhao" "Local constraints imply bounded extrema" OR "Conjecture 9.6"` -> `0` resolutions.

## Coverage Gaps (re-check at Gate 3)
- Paywalled *AMM* 2017 PDF (vs. `arXiv:1610.09210v2` checked verbatim) and non-arXiv 2017–2020 theses/lecture notes (*Gibbs Measures in Statistical Physics and Combinatorics*, *Extremal and probabilistic results for regular graphs*, *Structural Aspects of Graph Homomorphisms*) were not read cover-to-cover.
- `pequalnp.com`, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
