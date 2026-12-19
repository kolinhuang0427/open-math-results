# Gate 3 Novelty Receipt — `mprj-1606.05837-weighted-plurality-weak-fdrp`

- **Timestamp (UTC):** `2026-12-13T07:55Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples refuting `weak-FDRP` for weighted plurality `f^{PL}_{s_hat, w}` — or the zero-fixed-voters `s_hat = 0` Corollary — found across all refreshed local/live sources after blind Pro audit PASS `#567`)
- **Exact statement checked:** Reshef Meir, Maria Polukarov, Jeffrey S. Rosenschein, & Nicholas R. Jennings, *Acyclic Games and Iterative Voting*, `arXiv:1606.05837v1` / *Artificial Intelligence* **252**:100–122 (2017, `doi:10.1016/j.artint.2017.08.002`), §5.2 `plurality.TEAC_new.tex` L1273–1278: **"Conjecture: `f^{PL}_{s_hat, w}` is weak-FDRP (in particular weak-FIP)."** — **`weak-FDRP` disproved** (both for `s_hat = (0,1,2,3), w = (1,2,3)` and `s_hat = 0, w' = (2,4,6,1^{12})`, truthful start, 13-state closed direct-reply trap, 12-state sink SCC, 0 pure NEs). *(Parenthetical `weak-FIP` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T07:29Z–07:55Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:54Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1606.05837`, `mprj`, `fdrp`, or `plurality`.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`; `07:55Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,592` `hexagonmath` works, `1,975` `WATCHLIST.md` URLs.
3. **Live arXiv API (`07:54Z`):** `1606.05837v1` (`2016-06-19T07:16:28Z`, `doi:10.1016/j.artint.2017.08.002`) remains latest version.
4. **Citation graph refresh (`07:54Z`):** `CR AIJ17` = **`25`**, `OC AIJ17` = **`25`**, `S2 AIJ17` = **`36`** (all unchanged; ALL 36 titles + `6` arXiv HTML scans `2610.23040`, `2610.23330`, `2301.08873`, `2001.04216`, `1907.09100`, `1707.05619` gave `0/0/0/0/0` in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:29Z–07:54Z`):** `"1606.05837" "FDRP"` (`1`, `choco-atlas` provenance of *AIJ* 2017 itself), `"10.1016/j.artint.2017.08.002" "weighted"` (`5`, bibs/author XML/fractal noise), `repo:open-goat/pequalnp-proofs "1606.05837"` (`0`), `"weak-FDRP"` (`4`, `SLNSumEval` of *AIJ* 2017 itself).
6. **Fresh Web Search (`google_search`, `07:54Z`):** `"Complexity of (Non-)Convergence in Iterative Voting"` (`0` indexed results), `"weak-FDRP" OR "weakly-FDRP" "weighted" "plurality"` (`0` results).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Non-arXiv 2026 paper `Complexity of (Non-)Convergence in Iterative Voting` (S2 #3, returned `0` Google results) and paywalled Elsevier *AIJ* **252**:100–122 final PDF (vs. verbatim `arXiv:1606.05837v1` + `SLNSumEval`/`choco-atlas` excerpts) were not read in full.
- `S2 ARXIV:1606.05837/citations` returned `429` (covered via `S2 DOI:10.1016/j.artint.2017.08.002/citations` = `36` + `CR`/`OC` `25`).
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
