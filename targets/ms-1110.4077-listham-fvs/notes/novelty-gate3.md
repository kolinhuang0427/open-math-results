# Gate 3 Novelty Receipt — `ms-1110.4077-listham-fvs`

- **Timestamp (UTC):** `2026-12-13T10:47Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (with required `arXiv:2101.09414v2` prior-work disclosure on `vc(H)`, now properly incorporated in `TARGET.md` and `PROOF.md` per `#839` and verified by blind Pro audit PASS `#850`!)
- **Exact statement checked:** Kitty Meeks & Alexander Scott, *The parameterised complexity of list problems on graphs of bounded treewidth*, `arXiv:1110.4077v3` (Aug 4, 2016) / *Information and Computation* **249**:185–204 (2016, `doi:10.1016/j.ic.2016.08.001`), §Open Problems (`arXiv_ListProblems_Revised2.tex` L531):
  - **Theorem 1 (`fvs(H)` / distance to linear forest — `W[1]`-hard + `ETH`-tight `f(k) |V|^{o(sqrt(k))}`):** **100% NOVEL**, zero prior resolutions.
  - **Theorem 2 (`vc(H)` — linear `(2k+1)`-vertex kernel & single-exponential `O^*(4^k)`):** **Tightens prior work** `arXiv:2101.09414v2` (Gima–Hanaka–Kiyomi–Kobayashi–Otachi, 2021, rev. Mar 31, 2023, Obs. 0.G.1: `FPT` by `td(H)` via `|V| < 2^{td}` / `n!`, implying `FPT` by `vc(H)` via `td <= vc + 1`).

## Fresh Gate 3 Checks Run (`2026-12-13T10:31Z–10:47Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `10:46Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1110.4077`, `listham`, `List Hamilton`, or `Meeks`/`Scott`.
2. **Fresh Watch Sweeps (`#818`, `#821`, `#822` — `10:26Z–10:28Z`):** `watch-c-1` Sweep 300 (`31/31` repos OK), `watch-c-2` (`3,605` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 15 (`2,105` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`10:46Z`):** `1110.4077v3` (`2016-08-04T13:29:25Z`) and `2101.09414v2` (`2023-03-31T09:45:12Z`) remain latest versions.
4. **Citation graph refresh (`10:46Z`):** `CR IC16` = **`7`**, `OC IC16` = **`10`**, `S2 IC16` = **`10`** (all unchanged; ALL `10` S2 titles + `2608.19852` HTML + `2101.09414v2` Obs. 0.G.1 verbatim verified in Gate 2!).
5. **GitHub Code Search (`gh api search/code`, `10:31Z–10:46Z`):** `"10.1016/j.ic.2016.08.001"` (`0`), `repo:open-goat/pequalnp-proofs "1110.4077"` (`0`), `"list hamilton" OR "list hamiltonian" "feedback vertex"` (`2`, unrelated `ssenge/LAIF`), `"1110.4077"` (`163`, `graph-conjectures` List Edge Colouring Conj. JSON + noise).
6. **Web Search (`google_search`, `10:31Z`):** Clean (`0` prior `fvs(H)` resolutions).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `S2 ARXIV:1110.4077/citations` returned HTTP `429` at Gate 2 (covered via `S2 DOI:10.1016/j.ic.2016.08.001` = `10` + `OC` `10` + `CR` `7`); `2008.07425` (Grundy coloring) HTML timed out.
- Elsevier-paywalled *I&C* **249**:185–204 final PDF (vs. `arXiv:1110.4077v3` & `treewidthlist.pdf`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
