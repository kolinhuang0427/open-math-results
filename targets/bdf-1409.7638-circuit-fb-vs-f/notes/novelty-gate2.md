# Gate 2 Novelty Receipt — `bdf-1409.7638-circuit-fb-vs-f`

- **Timestamp (UTC):** `2026-12-13T08:13Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#593`: **ZERO prior resolutions** of `CD_{fb} > CD_f` or `CD_{fbr} > CD_{fr}` found across ALL **`17` S2 citers** of *Adv. Geom.* **16**(4):511–530 (2016), **`9/9` full-text arXiv HTML scans** [incl. `2602.06958` Feb 2026!], `CR`/`OC` `14`, `origin/main`, `hexagonmath` [`3,592`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and `6` targeted web queries!)
- **Corrected DOI note:** Crossref verifies the exact DOI of *Edges versus circuits: a hierarchy of diameters in polyhedra*, *Adv. Geom.* **16**(4):511–530 (2016), is **`10.1515/advgeom-2016-0020`** (not `0018` as currently written in `TARGET.md` L9, and not `0012` as noted in `#593`).
- **Exact statement checked:** Steffen Borgwardt, Jesús A. De Loera, & Elisabeth Finhold, `arXiv:1409.7638v2` / *Adv. Geom.* **16**(4):511–530 (2016), `CircuitDiameterHierarchy.tex` L545: strictness of `CD_{fb} >= CD_f` and `CD_{fbr} >= CD_{fr}` (proved on a vertex pair `(v^(1), v^(2))` of an explicit 18-facet 6D polytope `P`: `CD=3 < CD_f=CD_{fr}=4 < CD_{fb}=CD_{fbr}=5 < CD_{fs}=6`). *(Leaves open dim 5 and global polytope diameter over all pairs.)*

## Sources & Exact Queries Run

1. **`origin/main` dedup (`08:10Z`), `novelty_grep.py` (`293` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,592` works):** `0` relevant hits (`2611.00740` is cocircuit diameter of an oriented matroid, `IIS-C-4030` is even delta-matroids, `2612.17000v1` is DL-Lite planning by Borgwardt — all distinct).
2. **Live arXiv API (`08:10Z`):** `1409.7638v2` (`2014-11-26T17:29:54Z`) remains latest version.
3. **Exhaustive Citation Tracking (`10.1515/advgeom-2016-0020` & `ARXIV:1409.7638`):**
   - `CR AdvGeom16`: **`14`**, `OC AdvGeom16`: **`14`**, `S2 ARXIV:1409.7638`: `14`, `S2 DOI:10.1515/advgeom-2016-0020/citations`: **`17` works** (ALL 17 titles inspected!).
   - **Full-text HTML scanned (`9` highest-risk arXiv citers):** `2602.06958` (*Circuit Diameter of Polyhedra is Strongly Polynomial*, Feb 2026), `2410.00656`, `2402.01066`, `2302.03977` (*counterexamples to Hirsch*), `2111.07913`, `1912.02439`, `1712.01933`, `1709.09642`, `1611.08039` (*On the Circuit Diameter Conjecture*) — **ALL `9/9` gave `0/0/0`** for `non-backwards|backward`, `CD_{fb}|fbr`, and `repetition|repetitions`!
   - Remaining 8 titles (`2506.12774`, `2403.07387`, `2312.12388`, `2108.03616`, `1911.08636`, `1909.12863`, `1904.05406`, `1811.00444`): distinct problems (Delta-modular vertices, parking polytopes, pseudoflows, circuit imbalances, pivot rules, clustering, circuit enumeration).
4. **GitHub Code Search (`gh api search/code`, `08:10Z`):** `"1409.7638"` (`23`, seismic/game/scan noise), `"circuit diameter" "backward"` (`35`, daily-arxiv of `2602.06958` Feb 2026!), `"CD_fb" OR "CD_{fb}"` (`0`), `repo:open-goat/pequalnp-proofs "1409.7638"` (`0`).
5. **Targeted Web Searches (`google_search`, `08:10Z–08:11Z`):** Covered `1409.7638`/`Edges vs Circuits`, `Borgwardt–Viss`/`Grewe`/`Kafer`, `Dadush–Koh–Natura–Végh`, `Cardinal–Steiner`, `repetition`/`backward` strictness -> `0` prior resolutions (note `2510.01916` is *Short circuit walks in fixed dimension*, `2502.16398` is `Pi_2^p`-hardness, `2602.06958` is `O(m^2 log m)` bound).

## Coverage Gaps (re-check at Gate 3)
- De Gruyter-paywalled *Adv. Geom.* **16**(4):511–530 final PDF (vs. verbatim `arXiv:1409.7638v2`) and Elisabeth Finhold's TUM thesis (`mediatum.ub.tum.de/doc/1233751/document.pdf`) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
