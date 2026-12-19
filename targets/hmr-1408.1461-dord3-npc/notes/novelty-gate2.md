# Gate 2 Novelty Receipt — `hmr-1408.1461-dord3-npc`

- **Timestamp (UTC):** `2026-12-13T07:48Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `NP`-completeness proof for `DORD(F)` with fixed `F subseteq D_3` found in any searched source; live arXiv API confirms `1408.1461v1`, `CR ESA14` `8` / ALL **`27` S2 citers** inspected by title + HTML scans of `6` highest-risk citers ALL `0` hits for `DORD`/`digon`/`Betweenness`/`1408.1461`, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Pavol Hell, Bojan Mohar, & Arash Rafiey, *Ordering without forbidden patterns*, `arXiv:1408.1461v1` / *ESA 2014* (LNCS 8737:554–565, `doi:10.1007/978-3-662-44777-2_46`), §Conclusion `main.tex` L1473–1490: *"whether the problem `DORD(F)` is polynomial for every set `F subseteq D_3`"* — answered **NO** (assuming `P != NP`) via explicit 13-pattern set `F = F_1 union F_2 subseteq D_3` of loopless 3-vertex ordered digraphs (permitting digons) by reduction from `Betweenness` (Opatrny 1979). *(Strictly narrower oriented-graph variant forbidding digons and undirected dichotomy conjecture at L1492 are explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`07:46Z`), `isitsolved_watch.py`, `novelty_grep.py`, & `hexagonmath/works.json` (`3,592` works):** `0` relevant hits (`origin/main` `0`, `hexagonmath` `0`, `isitsolved` `0` relevant).
2. **Live arXiv API (`07:47Z`):** `1408.1461v1` (`2014-08-07T01:57:54Z`), `2504.13268v2` (`2026-01-08`), `2003.05606v2` (`2023-01-13`) verified latest.
3. **Exhaustive Citation Tracking (`10.1007/978-3-662-44777-2_46` & `ARXIV:1408.1461`):**
   - `CR ESA14`: `8` (`OC` timed out).
   - `S2 ARXIV:1408.1461/citations`: `200`, **`27` works** (ALL 27 titles inspected!).
   - **HTML scanned (`6` highest-risk citers):** `2504.13268` (*Dichotomy for orderings?* 2026), `2003.05606` (*Orientations without forbidden patterns on three vertices*), `1812.05913` (*Graph classes and forbidden patterns on three vertices*), `2503.07409` (*2-edge-colourings*), `1804.05258` (*Interval-Like Graphs and Digraphs*), `2112.00154` (*Circular orderings*) — **ALL `6/6` gave `0` hits** for `DORD`, `digon`, `Betweenness`, and `1408.1461`!
   - Remaining 21 titles (temporal comparability/corridor graphs, interval `H`-graphs, 12-representable graphs, proper chordal/strong cocomparability, grounded intersection/L/stick graphs, `Min-Orderable Digraphs` 2020, simple-triangle/interval bigraphs, etc.): none claim `NP`-completeness of `DORD(F)` for fixed `F subseteq D_3`.
4. **GitHub Code Search (`gh api search/code`, `07:47Z`):** `"1408.1461"` (`127`, arXiv metadata/data noise), `"DORD" "Hell" "Mohar"` (`3,016`, name-list noise), `repo:open-goat/pequalnp-proofs "1408.1461"` (`0`).
5. **Web Search (`google_search`, `07:46Z`):** `"1408.1461" OR "DORD" "ordered digraphs" "Hell" "Mohar" "Rafiey"` (`0`), `"D_3" "DORD" "NP-complete" OR "dichotomy" "forbidden" "digraph" "ordering"` (`0`).

## Coverage Gaps (re-check at Gate 3)
- `OpenCitations` for `10.1007/978-3-662-44777-2_46` timed out; non-arXiv 2020 paper *Min-Orderable Digraphs* and 2026 paper *On Graphs Which Have Locally Complete 2-Edge-colourings* were not read cover-to-cover.
- `"DORD" "Hell" "Mohar"` GH code search has heavy name-list noise (`3,016`, top 5 checked).
- Paywalled *ESA 2014* final PDF (vs. verbatim `1408.1461v1`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
