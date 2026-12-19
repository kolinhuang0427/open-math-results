# Gate 2 Novelty Receipt — `okamoto-2009-matchings-ordered`

- **Timestamp (UTC):** `2026-12-14T07:25Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of `#Matchings` ($\mu(G)$, all matchings — not just `#PM`) on **any** of the four Okamoto–Uehara–Uno *WG 2009* classes — bipartite permutation (= monotone), proper/unit interval, interval, and interval bigraphs — across untruncated `origin/main:RESULTS.md` [`11,034` lines] & `targets/` [`1,904`], `429` snapshots, `hexagonmath` [`3,853`], live `isitsolved`, **ALL `21/21` `S2` + ALL `12/12` `OC` forward citers of the true *WG 2009* DOI `10.1007/978-3-642-11409-0_26`**, **full TeX scan of `arXiv:2609.18132v1`**, `tools/arxiv_fetch.py`, live zero-`429` `gh api` issue/PR/code sweep, and web search!)
- **Exact statement checked:** Yoshio Okamoto, Ryuhei Uehara, & Takeaki Uno, *"Counting the Number of Matchings in Chordal and Chordal Bipartite Graph Classes"*, *WG 2009*, LNCS **5911**:296–307 (`doi:10.1007/978-3-642-11409-0_26`, **NOT** `_27` which is *Distance d-Domination Games*; author PDF `matchchordal.pdf` p. 2): exact complexity (`#P`-complete vs `FP`) of computing $\mu(G)$ (number of all matchings, not necessarily perfect) on (1) **bipartite permutation graphs** (= monotone / proper interval bigraphs), (2) **proper/unit interval graphs**, (3) **interval graphs**, and (4) **interval bigraphs**. *(Prerequisite note: proof invokes `arXiv:2609.18132v1` Thm. `thm:word-hard`, a Sept. 16, 2026 preprint not yet peer-reviewed — disclose clearly in `RESULTS.md` if reported!)*

## Sources & Exact Queries Run (`2026-12-14T07:22Z–07:25Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`07:22Z`):**
   - `git fetch origin main && git show origin/main:RESULTS.md` (`11,034` lines): `uehara|11409-0_27|2609\.18132|matchchordal|hosoya` = `2` hits (`L9603–9605`, Ito et al. weighted matching reconfig); `#/number of/counting matchings` on ordered classes = **`0`**; `\bokamoto\b` = `8` hits (Ito + our own Report `#393` `okamoto-2008-forest-counting`, Tutte $T_G(2,1)$ on cographs).
   - `git ls-tree --name-only origin/main targets/` (`1,904` total): `13` matching-related folders, **0** overlap.
2. **Local Snapshots & Feeds (`07:22Z–07:23Z`):**
   - `watch/snapshots/**` (`429` files, post-Sweep-318 `#1570`): `2` hits (`_search_sweep318.md:30–31`, `2609.18132` = `0/0`).
   - `watch/snapshots/hexagonmath/works.json` (`3,853` works): `6` orthogonal hits (dissections, Catalan constant, cubic-lattice dimer constant, pseudoline arrangements).
   - `tools/isitsolved_watch.py query 2609.18132 matchchordal "interval bigraphs" "bipartite permutation" "Okamoto Uehara"`: `0` on 4 exact queries; `bipartite permutation` returned generic token matches only (`IIS-C-3514`, `IIS-C-2584`, etc.).
3. **Exhaustive Forward Citation Graphs — True DOI `10.1007/978-3-642-11409-0_26` (`S2: 8e65d2da352d2a7cba81a09ec30418c9d598ca22`, `07:22Z–07:24Z`):**
   - **`OC` = `12/12` AND `S2` = `21/21` (`22` unique citers total — ALL inspected, ZERO settle `#Matchings` on the 4 classes!):**
     - `[2026]` Liu, `arXiv:2609.18132v1` (*Hidden Circuits and Exact Counting in Ordered Graphs*): **full TeX scanned** (`exact-perfect-matchings-graph-classes.tex` — `0` hits for `all matchings|not necessarily|imperfect|partial matching|total number of matchings|hosoya|monomer`; proves `#PM` only!).
     - `[2025]` `arXiv:2507.08541v2` (OC, *H-Planarity and Parametric Extensions*): abstract read — weighted *perfect* matchings on bounded $H$-planar tw/td.
     - `[2024]` Kawahara et al. (`10.1016/j.tcs.2024.114591`) & `[2022/2023]` `2212.07119` (`10.1007/978-3-031-27051-2_14`): enumerating non-isomorphic intersection/perfect graphs.
     - `[2024]` `2401.03924v1` (STACS 2024): Exact Matching (red/blue edges) decision problem.
     - `[2022]` `2210.15014v1`: `#PM` on dense graphs ($\alpha \le 2$ / bipartite $\alpha \le 2$).
     - `[2021]` `2101.01997v1`: `#IS` on strongly orderable graphs (notes `#Matchings` `#P`-hard on chordal/chordal bipartite).
     - `[2019]` `1908.03252` (`10.1007/978-3-030-30048-7_5`, CP 2019): ADD symbolic permanent solver.
     - `[2018]` `1807.04803v3` (+ duplicate): maximal near-perfect matchings in quasirandom/dense graphs.
     - `[2017]` `2006.15905` (`10.1007/978-3-319-67190-1_3`): online fair division.
     - `[2017/2019]` Dyer–Müller `1705.05790` (*SIDMA 2019*): switch chain for `#PM` / `QMonotone` / `QChains`.
     - `[2015/2016]` Dyer–Müller `10.5802/afst.1469` (*Ann. Fac. Sci. Toulouse* 24, 2015): switch Markov chain ergodicity/mixing for matchings (approximate, not exact `#Matchings`).
     - `[2015/2017]` Dyer–Jerrum–Müller `1501.07725` (`10.1145/2822322`, *JACM 2017*): switch chain rapid mixing for `#PM` on monotone graphs.
     - `[2014]` Djelloul (*IWOCA 2014*, `10.1007/978-3-319-19315-1_12`): *Solving Matching Problems Efficiently in Bipartite Graphs* (general bipartite matching algorithms; not `#Matchings` on the 4 classes — note DBLP gap below).
     - `[2013]` `10.1201/b16132-32` (*Factors and Factorization* handbook chapter).
     - `[2012]` Couturier et al. (`10.1007/978-3-642-32241-9_12`, minimal FVS) & Izumi–Wadayama (`1109/FOCS.2012.28`, general permanent).
     - `[2011]` Kijima–Okamoto–Uno (`10.1007/978-3-642-22685-4_2`, `#DS`) & Menibus–Uno (`1806.00791`, `10.1007/978-3-642-20877-5_47`, maximal matchings & linear forests on bounded cw).
     - Plus `2` duplicate/journal-issue stubs (`CorpusId:268055169`, `33198355`).
   - **`OC 10.48550/arXiv.2609.18132` (`200 OK`):** **`0`** citers.
4. **`tools/arxiv_fetch.py` (`07:22Z–07:24Z`):**
   - `all:"matchings" AND (all:"bipartite permutation" OR all:"interval bigraph" OR all:"proper interval" OR all:"unit interval")`: `40` hits (top `20` printed — only `2609.18132v1` relevant; `2610.41502v1` is acyclic sink/weighted matching polynomials of unit interval graphs).
   - `all:"number of matchings" AND all:"interval"`: `8/8` orthogonal (ATE estimators, ordered Ramsey, heat recovery).
5. **Live GitHub API (`gh api`, `07:22Z–07:24Z`, zero `429`!):**
   - `search/issues`: `"2609.18132"` `0/0` (`issue/pr`, confirmed in Sweep 318 `#1570`); `matchings "bipartite permutation"` `27/9`, `matchings "unit interval"` `61/17`, `matchings "interval bigraph"` `2/0` — top hits orthogonal (`grandchallenge/COMPUTATIONAL-DIFFICULTY-ATLAS#49` inspected directly -> editorial review of general permanent/Valiant `#P` chapter C13).
   - `search/code`: `"matchchordal"` = **`0`**, `repo:open-goat/pequalnp-proofs ("2609.18132" OR "matchchordal")` = **`0`**, `repo:1337isnot1337/solved-conjectures ("2609.18132" OR "interval bigraph")` = **`0`**, `"11409-0_26"` = `3` (bib/IRSurvey), `"2609.18132"` = `5` (digests/CSV noise), `"bipartite permutation" "number of matchings"` = `6` (dblp/OEIS/RNN noise), `"unit interval" "counting matchings"` = `13` (`minormobius/agent01` & `CCF-Rec-Paper-DB/ESA.json` inspected directly -> orthogonal!), `"interval bigraph" matchings` = `12` (`SIDMA.json` inspected directly -> orthogonal!).
6. **Live Web Search (`google_search`, `07:22Z–07:24Z`):** `12` queries (incl. *WG 2009* journal-version check — none found; `OUU WG09` still cited as WG 2009 LNCS 5911 in `2210.15014` & `2609.18132`! — plus `"counting matchings"`, `"Hosoya index"`, `"monomer-dimer"`, `AFST 2015/2016`, `IWOCA 2014`, `2609.18132`): **`0`** prior resolutions.

## Honest Coverage Gaps (re-check at Gate 3)

- `S2 ARXIV:2609.18132` returned `429` (`OC=0` live; paper is only 3 months old, Sept. 16, 2026); CrossRef (`429`), OpenAlex daily quota (`429`), and DBLP API (Anubis) were unavailable.
- Djelloul (*IWOCA 2014*, `10.1007/978-3-319-19315-1_12`) and *Factors and Factorization* (`10.1201/b16132-32`) returned empty web-search snippets — inspect `IWOCA 2014` abstract/PDF at Gate 3 if reachable (low risk, title focuses on bipartite matching optimization/enumeration).
- `10.5802/afst.1469` (Dyer–Müller 2015) was verified via *SIDMA 2019* citations & abstract (switch chain ergodicity/mixing, not exact `#Matchings`), not full PDF.
- `ordered matchings` arXiv hits `21–40` (pre-2024), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
