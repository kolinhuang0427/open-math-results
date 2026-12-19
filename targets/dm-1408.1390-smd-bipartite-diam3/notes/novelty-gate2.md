# Gate 2 Novelty Receipt — `dm-1408.1390-smd-bipartite-diam3`

- **Timestamp (UTC):** `2026-12-13T09:28Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#712`: **ZERO prior polynomial-time exact algorithms or hardness results for `Strong Metric Dimension` on bipartite graphs of `diam(G) <= 3`** found across ALL **`13` S2 citers** of *DAM* 2017 `10.1016/j.dam.2016.12.021`, `CR` `10`/`OC` `11`, **`5/5` full-text arXiv HTML scans incl. `2608.06747` (August 2026!)**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Bhaskar DasGupta & Nasim Mobasheri, *On optimal approximability results for computing the strong metric dimension*, `arXiv:1408.1390v2` / *Discrete Appl. Math.* **221**:18–24 (2017, `doi:10.1016/j.dam.2016.12.021`), §Conclusion Open Questions 1–2 (`L1012` & `L1015`): **`sdim(G)` is solvable exactly in `O(n^{2.5})` time on every connected bipartite graph with `diam(G) <= 3`** (false-twin quotient + König's theorem + Hopcroft–Karp; sharp dichotomy vs. `diam >= 4` `NP`-complete & UGC `(2-eps)`-inapproximable). *(Linear kernel `L1018` & non-bipartite `diam <= 3` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:24Z`):** Only unrelated span-dimension `sdim_F(f)` (`[RBG01]`); **`0` hits** for `1408.1390`, `strong metric`, `DasGupta`, or `Mobasheri`.
2. **`novelty_grep.py` (`303` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `09:24Z`):** `0` relevant hits (unrelated `Dimensions`/`Dasgupta` substrings only).
3. **Live arXiv API (`09:24Z`):** `1408.1390v2` (`2016-10-20T08:16:44Z`, `10.1016/j.dam.2016.12.021`) and `1612.02843v1` (`2016-12-08`) remain latest versions.
4. **Exhaustive Citation Tracking (`10.1016/j.dam.2016.12.021`):**
   - `CR DAM17`: **`10`**, `OC DAM17`: **`11`**, `S2 DAM17`: **`13` works** — ALL 13 titles inspected!
   - **Full-text HTML scanned (`5/5` highest-risk arXiv citers):**
     - **`2608.06747` (August 2026, *On the Hardness of Strong Metric Dimension*):** `bipartite: 0, diam 3: 0` (proves `NP`-completeness on non-bipartite `diam = 2` and constant pathwidth/FVS only!).
     - **`2107.04877`** (*Metric dimension related parameters survey*), **`2309.17419`** (*Enumerating Minimal Solution Sets*), **`2307.08149`** (*Double-Exponential Lower Bounds by Treewidth*), **`1612.02843`** (*Strong resolving graphs: realization & characterization* — only mentions `diam = 3` for non-bipartite `K_{n1} x K_2` and notes bipartite `diam = 2` is `K_{k,l}`): **ALL `5/5` gave `0` hits** for bipartite `diam <= 3` polynomial-time algorithm!
5. **GitHub Code Search (`gh api search/code`, `09:24Z`):** `"1408.1390"` (`79`, NSF page/seismic/ADAS/theoremkb noise), `"strong metric dimension" "bipartite" "diameter"` (`25`, `dblp.yaml`/`FUIN`/noise — top 5 checked), `repo:open-goat/pequalnp-proofs "1408.1390"` (`0`).
6. **Web Search (`google_search`, `09:24Z`):** `"strong metric dimension" "bipartite" "diameter" "3" OR "polynomial" OR "NP-hard" OR "König"`, `"1408.1390" OR "DasGupta" "Mobasheri" "strong metric dimension" "bipartite"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *DAM* **221**:18–24 final PDF (vs. verbatim `arXiv:1408.1390v2`) and non-arXiv items in the `13` S2 citers (e.g., *On the Geodesic Identification of Vertices in Convex Plane Graphs* 2020) were not read cover-to-cover.
- `"strong metric dimension" "bipartite" "diameter"` GH code search (`25` total, top 5 inspected).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
