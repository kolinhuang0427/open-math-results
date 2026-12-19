# Gate 2 Novelty Receipt — `aravind-1407.7156-planar-hfree-ed`

- **Timestamp (UTC):** `2026-12-13T09:59Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#760`: **ZERO prior no-polynomial-kernel proofs for `Planar H-free Edge Deletion`** found across *Algorithmica* 2016 `10.1007/s00453-016-0215-y` [`CR` `3`, `OC` `4`, ALL **`8` S2 citers**], *IPEC 2014* `10.1007/978-3-319-13524-3_3` [`CR`/`OC` `2`], `S2 DOI:10.1137/16M1055797` [ALL **`28` citers**], **`6/6` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** N. R. Aravind, R. B. Sandeep, & Naveen Sivadasan, *On Polynomial Kernelization of `H`-free Edge Deletion*, `arXiv:1407.7156v2` / *IPEC 2014* (`doi:10.1007/978-3-319-13524-3_3`) / *Algorithmica* (2016, **`doi:10.1007/s00453-016-0215-y`**), `ed.tex` L415–417: **NO polynomial kernel (and no polynomial compression) unless `NP subseteq coNP/poly`**, even for singleton `H = {(C_{12} square K_2) vee_{4,11} (K_3, K_3)}` (28 vertices, 42 edges, connected planar). *(Full dichotomy over all finite planar `H`, e.g. 3-connected planar `H`, `C_4/C_5`, `P_4/P_5`, explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:55Z`), `novelty_grep.py`, `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`IIS-O-7045` *dichotomy for edge deletion* is `[open]`; `aravind-attack` Sweep 298 GH issues/PRs `0/0`).
2. **Live arXiv API (`09:55Z`):** `1407.7156v2` (`2014-11-18T06:26:17Z`) remains latest version.
3. **Exhaustive Citation Tracking:**
   - `CR Algorithmica 2016` (`10.1007/s00453-016-0215-y`): `3`, `OC`: `4`, **`S2 DOI` & `S2 ARXIV:1407.7156`**: **`8` works** — ALL 8 titles inspected!
   - `CR IPEC 2014` (`10.1007/978-3-319-13524-3_3`): `2`, `OC`: `2`.
   - `S2 Cai-Cai SIDMA` (`10.1137/16M1055797`): **`28` works** — ALL 28 titles inspected!
   - **Full-text HTML scanned (`6` highest-risk arXiv citers):**
     - **`2004.11761`** (*Incompressibility of H-free edge modification problems*): `planar: 0`!
     - **`2001.06867`** (*Survey of edge modification*): `62` `planar` mentions — checked every `planar..kernel` match (`0` hits for planar `H`-free Edge Deletion incompressibility!).
     - **`2609.09715`** (*NP-Hardness of the H-Free Edge-Deletion Problem*, Sept 2026): `planar: 0, polynomial kernel: 0`!
     - **`2612.04656`** (*Subexponential parameterized algorithms*, Dec 2026): `planar: 0, polynomial kernel: 0`!
     - **`2510.14674`** (*F-subgraph-free Edge Deletion*, Oct 2025): FPT time only (`polynomial kernel: 1` unrelated Hamilton cycle remark).
     - **`1507.08792`** (*Diamond-free Edge Deletion*): `planar: 0`!
4. **GitHub Code Search (`gh api search/code`, `09:55Z`):** `"1407.7156"` (`5`, weekly arXiv/seismic/eBOSS noise), `"H-free edge deletion" "planar" "kernel"` (`6`, `Algorithmica.json`/RSS only), `repo:open-goat/pequalnp-proofs "1407.7156"` (`0`).
5. **Web Search (`google_search`, `09:55Z`):** Covered `H-free edge deletion planar kernel`, `1407.7156 Aravind Sandeep Sivadasan 2015..2026`, `planar edge deletion no polynomial kernel coNP/poly` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled *Algorithmica* 2016 final PDF (vs. verbatim `arXiv:1407.7156v2`) and non-arXiv items among the `8` + `28` citers (e.g., *Compressing Bounded Degree Graphs* 2016, *Parameterized Graph Modification Algorithms* thesis 2015) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
