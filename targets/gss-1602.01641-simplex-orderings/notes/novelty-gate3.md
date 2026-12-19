# Gate 3 Novelty Receipt — `gss-1602.01641-simplex-orderings`

- **Timestamp (UTC):** `2026-12-13T08:58Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs of Conjecture 1 or counterexamples to Conjecture 2 found across all refreshed local/live sources after blind Pro audit PASS `#669`)
- **Exact statement checked:** Emeric Gioan, Kevin Sol, & Gérard Subsol, *Orientations of Simplices Determined by Orderings on the Coordinates of their Vertices*, `arXiv:1602.01641v1` (Feb 4, 2016; prelim. *CCCG 2011*, pp. 187–192), §3.2 Conjecture 1 (`L898–901`: **TRUE** for all `n >= 2`, explicit repeated-monomial formal expression under L774–817) and §3.3 Conjecture 2 (`L1020–1023`: **FALSE** at `n = 5`, dim `4`, via explicit `C^*` and bonus `C^+`). *(Multiplicity-free `{0, +-1}` formal expressions, partial orderings, and enumeration excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T08:38Z–08:58Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `08:57Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1602.01641`, `gss-`, `Gioan`, `Subsol`, or `simplex ordering`.
2. **Fresh Watch Sweeps (`#626`, `#627`, `#630` — `08:24Z–08:27Z`; `08:55Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,593` `hexagonmath` works, `2,013` `WATCHLIST.md` URLs.
3. **Live arXiv API (`08:57Z`):** `1602.01641v1` (`2016-02-04T11:26:14Z`) remains latest version.
4. **Citation graph refresh (`08:57Z`):** `S2 1602.01641` = **`2`** (unchanged: `2509.01581` gauge theory + Kevin Sol's 2013 French PhD thesis; Gioan's LIRMM page clean in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `08:38Z–08:57Z`):** `"1602.01641" "formally fixed"` (`0`), `"linear ordering configuration" "simplex"` (`0`), `repo:open-goat/pequalnp-proofs "1602.01641"` (`0`).
6. **Fresh Web Search (`google_search`, `08:57Z`):** `"formally fixed by expansion" OR "linear ordering configuration" "simplex" "Gioan"` (only original *CCCG 2011* PDF).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- *CCCG 2011* proceedings (pp. 187–192) is not indexed with a DOI in Crossref/S2; Kevin Sol's 2013 French thesis (`lirmm`) and non-arXiv oriented-matroid theses were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
