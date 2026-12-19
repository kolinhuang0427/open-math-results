# Gate 2 Novelty Receipt — `bdes-1704.00379-cograph-pthin`

- **Timestamp (UTC):** `2026-12-13T16:04Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1243`: **ZERO prior polynomial-time algorithms or hardness proofs for unbounded `pthin(G)` on cographs or trivially perfect graphs** found across *DAM* **261**:78–92 [2019] `10.1016/j.dam.2018.03.072` [`CR=21, OC=20, S2=32`], `arXiv:2611.23576v1` [Nov 17, 2026, `S2=0`], **`ericbrandwein/thinness-modular-cardinality` [`pushed_at: 2026-12-11` — `main.tex` inspected directly!]**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/354`], `hexagonmath` [`3,687`], `isitsolved`, **zero-429 live GH code & issue checks (`0/0/0/0`)**, and web search!)
- **Exact statement checked:** Flavia Bonomo & Diego De Estrada, *On the thinness and proper thinness of a graph*, `arXiv:1704.00379` / *DAM* **261**:78–92 (2019, `doi:10.1016/j.dam.2018.03.072`); Bárbara Rivero, Eric Brandwein, & Flavia Bonomo-Braberman, *Proper thinness at most 2: threshold and trivially perfect graphs*, `arXiv:2611.23576v1` (Nov 17, 2026), `open:cographs` (`L1553–1555`) & `open:pthin-tp` (`L1534–1536`): **exact deterministic `O(n^2)`-time algorithm computing unbounded `pthin(G)` (and a certifying strongly consistent solution) for ALL cographs and trivially perfect graphs**. *(Interval graphs, trees, forbidden induced subgraphs for `k >= 3`, and general-graph fixed-`k` recognition explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`16:00Z`), `novelty_grep.py` (`0/354`), `isitsolved` (`0` relevant), & `hexagonmath/works.json` (`3,687`, `0`):** `0` hits.
2. **Exhaustive Citation Tracking (`14:07Z` & `16:03Z`):**
   - `10.1016/j.dam.2018.03.072` (*DAM* 2019): `CR=21, OC=20, S2=32` — all relevant titles inspected (`2611.23576`, `2505.11382`, `2501.11157`, `2501.11192`, `2303.06070`, `2202.12536`, `2104.03937`, `2006.16887`, `2006.16991`, `1709.05000` -> **`0` solving cograph `pthin`**!).
   - `10.1016/j.dam.2024.12.027`: `CR=1, OC=2, S2=1` (`2505.11382` trees `pthin = 2`).
   - `10.1016/j.procs.2025.10.338`: `CR=0, OC=0, S2=0`.
   - `S2 ARXIV:2611.23576`: **`0`** (`14:07Z`; transient `429` at `16:01Z`).
3. **Live GitHub Code, Author Repo & Issue/PR Checks (`14:07Z` & `16:01Z–16:03Z`, zero `429`!):**
   - **`ericbrandwein/thinness-modular-cardinality`** (`pushed_at: 2026-12-11T17:49:55Z`, **`main.tex` inspected directly**): `0` hits for `proper thinness` / `cograph pthin` (paper is `clustermc-vs-twin-cover`; `bnm.bib` only!).
   - `repo:open-goat/pequalnp-proofs "1704.00379"`: **`0`**; `"2611.23576"`: **`0`**.
   - `"proper thinness" "cographs"`: `2` (`bnm.bib` + `GDMC2024`).
   - `"2611.23576"`: `2` (radar/CSV noise); `"1704.00379" is:issue/is:pr`: **`0 / 0`**.
4. **Web Search (`google_search`, `14:07Z`):** 3 queries covering `proper thinness cographs`, `1704.00379`, `2611.23576` -> `0` prior resolutions (`2611.23576v1` Nov 17, 2026 confirms `open:cographs` & `open:pthin-tp` verbatim open).

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1704.00379` & `2611.23576` hit transient `429` at `16:01Z` (covered by `S2 DAM19 = 32` refreshed `16:03Z` + `S2 2611.23576 = 0` at `14:07Z`).
- Remaining non-top-10 hits of `"1704.00379"` (`23` hits, bib/CSV noise), Elsevier-paywalled *DAM* **261** PDF (vs. `1704.00379v3`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
