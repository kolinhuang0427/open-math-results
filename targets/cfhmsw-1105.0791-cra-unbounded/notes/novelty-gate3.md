# Gate 3 Novelty Receipt — `cfhmsw-1105.0791-cra-unbounded`

- **Timestamp (UTC):** `2026-12-13T09:45Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness proofs or polynomial-time algorithms for unbounded-radii `CRA` on collinear integer points / weighted paths found across all refreshed local/live sources after blind Pro audit PASS `#744`)
- **Exact statement checked:** Erin W. Chambers, Sándor P. Fekete, Hella-Franziska Hoffmann, Dimitri Marinakis, Joseph S. B. Mitchell, Venkatesh Srinivasan, Ulrike Stege, & Sue Whitesides, *Connecting a Set of Circles with Minimum Sum of Radii*, `arXiv:1105.0791v2` / *WADS 2011* (`10.1007/978-3-642-22300-6_16`) / *Comput. Geom.* **68** (2018, `doi:10.1016/j.comgeo.2017.06.002`), `cgta.tex` L136–139, L1732–1749: **unbounded-radii `CRA-Decision` is (weakly) `NP`-complete on `Z subset R^1` (`Z x {0}^{d-1}` under every `l_p`) and integer-weighted paths `P_{2n+2}` (`NP`-hard in `R^d`, `d >= 2`), with matching exact `O(m D)` pseudopolynomial DP**. *(Strong `NP`-hardness, general `R^2` `NP`-membership, and `f(k)` conjectures explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:26Z–09:45Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:44Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1105.0791`, `cra-`, `cfhmsw`, or `range assignment`.
2. **Fresh Watch Sweeps (`#724`, `#726`, `#727` — `09:27Z–09:32Z`):** `watch-c-1` Sweep 298 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1105.0791`), `watch-c-2` (`3,605` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 13 (`2,056` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`09:44Z`):** `1105.0791v2` (`2016-12-31T18:31:20Z`) remains latest version.
4. **Citation graph refresh (`09:44Z`):** `CR CGTA18` = **`2`**, `OC CGTA18` = **`1`**, `S2 CGTA18` = **`20`** (all unchanged; ALL `20` titles + `3/3` HTML scans [`1502.04533`, `1802.09505`, `2411.13171`] verified `0` hits in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `09:26Z–09:44Z`):** `"connected range assignment" "Subset Sum"` (`0`), `"connected range assignment" "NP-complete" OR "NP-hard"` (`0`), `repo:open-goat/pequalnp-proofs "1105.0791"` (`0`).
6. **Web Search (`google_search`, `09:26Z`):** Clean (`0` prior resolutions).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Elsevier-paywalled *CGTA* **68** (2018) final PDF (vs. verbatim `arXiv:1105.0791v2`), *WADS 2011* LNCS 6844 (no separate S2 check beyond `CGTA18`'s `20`), and non-arXiv 2020 thesis *Greedy approaches to approximation of some NP-hard combinatorial optimization problems* were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
