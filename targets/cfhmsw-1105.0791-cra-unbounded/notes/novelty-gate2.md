# Gate 2 Novelty Receipt — `cfhmsw-1105.0791-cra-unbounded`

- **Timestamp (UTC):** `2026-12-13T09:30Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `NP`-completeness proof or polynomial-time algorithm for unbounded-radii `Connected Range Assignment` (`CRA`) on collinear integer points / weighted paths found in any searched source; `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, live arXiv `1105.0791v2`, `CR` `2`/`OC` `1`/ALL **`20` S2 citers**, **`3/3` HTML scans**, `gh api search/code`, and web search all clean)
- **Exact statement checked:** Erin W. Chambers, Sándor P. Fekete, Hella-Franziska Hoffmann, Dimitri Marinakis, Joseph S. B. Mitchell, Venkatesh Srinivasan, Ulrike Stege, & Sue Whitesides, *Connecting a Set of Circles with Minimum Sum of Radii*, `arXiv:1105.0791v2` / *WADS 2011* (`10.1007/978-3-642-22300-6_16`) / *Comput. Geom.* **68** (2018, `doi:10.1016/j.comgeo.2017.06.002`), `cgta.tex` L136–139, L1732–1749: **unbounded-radii `CRA-Decision` is (weakly) `NP`-complete on collinear integer points `Z subset R^1` (and `Z x {0}^{d-1}` under every `l_p` metric) and integer-weighted paths `P_{2n+2}` (`NP`-hard in `R^d`, `d >= 2`), with matching exact `O(m D)` pseudopolynomial DP**. *(Strong `NP`-hardness, general `R^2` `NP`-membership, and `f(k)` conjectures explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:26Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1105.0791`, `cra-`, `cfhmsw`, or `range assignment`.
2. **`novelty_grep.py` (`298` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `09:26Z`):** `0` relevant hits (`NearFekete` / `Quartic Fekete` / `Chambers` substrings only).
3. **Live arXiv API (`09:26Z`):** `1105.0791v2` (`2016-12-31T18:31:20Z`), `2411.13171v1`, `1802.09505v2`, `1502.04533v1` remain latest versions.
4. **Exhaustive Citation Tracking (`10.1016/j.comgeo.2017.06.002`):**
   - `CR CGTA18`: `2`, `OC CGTA18`: `1`, `S2 CGTA18`: **`20` works** — ALL 20 titles inspected!
   - **Full-text HTML scanned (`3` highest-risk arXiv citers):**
     - **`1502.04533`** (*On the Minimum Cost Range Assignment Problem*): `0/0/0/0` for `Subset Sum|Partition`, `NP-complete|NP-hard`, `unbounded`, `1105.0791`.
     - **`1802.09505`** (*Faster Algorithms for some Optimization Problems on Collinear Points*): `0` hits for `unbounded` (solves disjoint disks, client-server coverage, point-interval coverage).
     - **`2411.13171`** (*ITCS 2025, Parameterized Geometric Graph Modification with Disk Scaling*): `unbounded` appears only for bit-length of coordinates in partial kernel.
   - Remaining titles (barrier coverage, greedy approaches thesis, maximizing covered area, bounded-hop, disjoint balls, strip cover, aligned disks): none resolve unbounded `CRA` complexity.
5. **GitHub Code Search (`gh api search/code`, `09:26Z`):** `"1105.0791"` (`242`, weekly arXiv/SuiteCRM/prolog noise), `"connected range assignment" "NP-complete" OR "NP-hard"` (`0`), `"10.1016/j.comgeo.2017.06.002"` (`1`, CSV), `repo:open-goat/pequalnp-proofs "1105.0791"` (`0`).
6. **Web Search (`google_search`, `09:26Z`):** Covered `connected range assignment unbounded/path/collinear NP-hard`, `1105.0791`, `range assignment 1D disk intersection Subset Sum` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *CGTA* **68** (2018) final PDF (vs. verbatim `arXiv:1105.0791v2`), *WADS 2011* LNCS 6844 (no separate S2 check beyond `CGTA18`'s `20`), and non-arXiv 2020 thesis *Greedy approaches to approximation of some NP-hard combinatorial optimization problems* were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
