# Gate 2 Novelty Receipt — `af-1602.06411-tc-cycles`

- **Timestamp (UTC):** `2026-12-13T09:12Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#690`: **ZERO prior `NP`-hardness proofs or polynomial-time algorithms for edge-weighted `TC` on temporal cycles** found across ALL **`51` S2 citers** of *ICALP 2016* `10.4230/LIPIcs.ICALP.2016.149`, `OC` `19`, **`5` HTML scans + `2612.14990` abstract**, **`2604.24227v1` April 2026 verbatim confirmation**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Kyriakos Axiotis & Dimitris Fotakis, *On the Size and the Approximability of Minimum Temporally Connected Subgraphs*, `arXiv:1602.06411v1` / *ICALP 2016* (LIPIcs **55**:149:1–149:14, `doi:10.4230/LIPIcs.ICALP.2016.149`), §1 `intro.tex` L42 & §5 `th:cycle`: **edge-weighted `TC`/`MTC` on proper temporal cycles `C_n` is strongly `NP`-hard** (with positive integer weights in `[1, O(n^2)]`, simultaneously for non-strict and strict temporal paths). *(Unweighted `w == 1` special case on cycles is explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:09Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1602.06411`, `tc-cycles`, `Axiotis`, `Fotakis`, or `temporally connected`.
2. **`novelty_grep.py` (`303` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `09:09Z`):** `0` relevant hits (`novelty_grep` hits are `2612.14990` [checked below] and `MAL` in Dec 2026 arXiv RSS).
3. **Exhaustive Citation Tracking (`10.4230/LIPIcs.ICALP.2016.149`):**
   - `OC ICALP16`: **`19`**, `S2 DOI:10.4230/LIPIcs.ICALP.2016.149/citations`: **`51` works** — **ALL `51` titles inspected (`1..51`)!** (`CR ICALP16` returned `404`.)
   - **Full-text HTML scanned (`5` highest-risk arXiv citers) + abstract (`2612.14990`):**
     - **`2604.24227v1` (April 2026, *Minimum Temporal Spanners in Happy Graphs*):** `cycle: 1, Axiotis: 6` — **verbatim snippet confirms:** *"This algorithm, presented in Section 4, is **the first nontrivial positive result for the problem, apart from the very special case that the input graph itself is a tree [3].**"*
     - **`2612.11340` (*Techniques for taming temporal graphs*, Dec 2026):** `0` hits for `cycle...NP-hard` / `TC...cycle`.
     - **`2312.06260` (*In search of the lost tree*, Dec 2023):** `0` hits for `cycle...NP-hard` / `TC...cycle`.
     - **`2312.07117` (*On inefficiently connecting temporal networks*, Dec 2023):** `108` `cycle` mentions (dense minimal labelling parity construction on cycles, not optimization complexity).
     - **`2202.05880` (*Optimum labelings for temporal connectivity*):** `0` hits for `cycle...NP-hard` / `TC...cycle`.
     - **`2612.14990` (Dec 2026, *Approximation for Connectivity Augmentation Problems on Temporal Graphs*):** abstract checked — general `TSA`/`TCA` approximation & `T>=6`/`T>=24` subexp. inapproximability, no cycle result.
   - Remaining 45 titles (temporal cliques/spanners, dynamic Steiner tree, random temporal graphs, infection tracing, waiting-time/restless paths, feedback edge sets, separators, treewidth): none address `TC` complexity on cycles.
4. **GitHub Code Search (`gh api search/code`, `09:09Z`):** `"1602.06411"` (`9`, `TemporalGraphs.jl` trees/theory & noise), `"temporally connected" "cycle" "NP-hard"` (`60`, `sota`/`arXiv-stats`/`TemporalGraphs.jl` top 5 checked), `repo:open-goat/pequalnp-proofs "1602.06411"` (`0`).
5. **Web Search (`google_search`, `09:09Z`):** Covered `temporally connected cycle NP-hard/polynomial Axiotis/Fotakis/MTC`, `1602.06411 cycle 2017..2026`, `temporalgraph.notion.site` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `CR` for `10.4230/LIPIcs.ICALP.2016.149` returned `404`; non-arXiv items in the `51` S2 citers (e.g., 2022 thesis *TEMPOGRAL*, *Temporal connectivity augmentation* 2026, *Spanner Enumeration* 2025) and `2612.14990` full PDF (no HTML) were not read cover-to-cover.
- `"temporally connected" "cycle" "NP-hard"` GH code search returned `60` total (top 5 inspected).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
