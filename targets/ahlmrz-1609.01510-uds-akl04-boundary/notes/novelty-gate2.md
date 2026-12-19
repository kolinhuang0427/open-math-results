# Gate 2 Novelty Receipt — `ahlmrz-1609.01510-uds-akl04-boundary`

- **Timestamp (UTC):** `2026-12-13T07:38Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior negative resolution of transforming `AKL04` boundary classes `T, Q_DS` via Lemma `lem:Q`'s co-bipartite operator `Phi^*` or uniqueness of `Phi^*(S)` inside `Phi^*(G)` found in any searched source; live arXiv API confirms `1609.01510v1` & `2612.09553v1`, `CR` `8` / `OC` `10` / ALL **`10` S2 citers** inspected, `2612.09553v1` HTML scanned verbatim, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Hassan AbouEisha, Shahid Hussain, Vadim Lozin, Jérôme Monnot, Bernard Ries, & Viktor Zamaraev, *Upper Domination: towards a dichotomy through boundary properties*, `arXiv:1609.01510v1` / *Algorithmica* **80**:2799–2817 (2018, `doi:10.1007/s00453-017-0346-9`), §Conclusion `main.tex` L1348–1352: transforming the other two `AKL04` boundary classes (`T, Q_DS`, plus Malyshev's `Q^*`) via Lemma `lem:Q`'s co-bipartite operator `Phi^*` — answered **NO** (`Phi^*(S) subsetneq Phi^*(T) subseteq Phi^*(Q_DS) = Phi^*(Q^*) = Phi^*(G)`), plus uniqueness theorem (`Phi^*(S)` is the unique boundary class for `UDS` in `Phi^*(G)` assuming `P != NP`).

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:37Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1609.01510`, `ahlmrz`, `uds`, `akl04`, or `Upper Dominating Set`.
2. **`novelty_grep.py` (`288` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,592` works, `07:37Z`):** `novelty_grep.py` surfaced only `2612.09553v1`; `isitsolved` `0` relevant hits; `hexagonmath` `0` hits.
3. **Live arXiv API (`07:37Z`):** `1609.01510v1` (`2016-09-06`) and `2612.09553v1` (`2026-12-06`) remain latest versions.
4. **Exhaustive Citation Tracking (`10.1007/s00453-017-0346-9` & `ARXIV:1609.01510`):**
   - `CR Algo18`: `8`, `OC Algo18`: `10`, `S2 DOI` & `S2 ARXIV:1609.01510`: identical **`10` works** (ALL 10 titles inspected):
     1. **`arXiv:2612.09553v1` (Dec 6, 2026, *The class of tripods is a boundary class for upper domination and upper irredundance*) — HTML scanned verbatim (`len=917,192`):** `co-bipartite: 0`! Resolves the *first* open question (`main.tex` L1342–1346, `S` itself) and explicitly states *"We do not know whether there are other boundary classes for either problem"*.
     2. Remaining 9 titles: `2502.10449` (MaxMin st-sep/OCT), `2309.14103` & MFCS 2026 (Upper Clique Transversal), `2302.09604` & `2009.09971` (MaxMin FVS), upper edge domination (TCS 2021), clique-width of bipartite graphs (2020), `1810.06872` (semitotal domination), DP extensions (2017) — none address `lem:Q` / `Phi^*(AKL04)`.
5. **GitHub Code Search (`gh api search/code`, `07:37Z`):** `"1609.01510"` (`20`, `GDMC2024` + physics/covid data); `"s00453-017-0346-9"` (`2`, bib CSV/YML); `"Upper Dominating Set" "boundary class"` (`3`, RSS feeds of `2612.09553`); `repo:open-goat/pequalnp-proofs "1609.01510"` (`0`).
6. **Web Search (`google_search`, `07:37Z`):** `"1609.01510" OR "s00453-017-0346-9" "boundary class" OR "unique" OR "Malyshev"`, `"Upper Dominating Set" "boundary class" 2018..2026` -> `0` prior resolutions of L1348–1352.

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled *Algorithmica* **80**:2799–2817 (2018) final PDF (vs. verbatim `arXiv:1609.01510v1`) and non-arXiv 2017–2021 papers were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
