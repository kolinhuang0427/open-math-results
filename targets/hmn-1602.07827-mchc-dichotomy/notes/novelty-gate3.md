# Gate 3 Novelty Receipt — `hmn-1602.07827-mchc-dichotomy`

- **Timestamp (UTC):** `2026-12-13T13:59Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of `MCHC(bipartite_tent)` or `MCHC(bipartite_net)` found across ALL refreshed local/live sources — **including live zero-429 GitHub code & issue searches** — after blind Pro audit PASS `#1103`!)
- **Exact statement checked:** Pavol Hell & Mayssam Mohammadi Nevisi, *Minimum Cost Homomorphisms with Constrained Costs*, `arXiv:1602.07827v3` (Aug 22, 2016) / *COCOON 2016* (`LNCS`, `doi:10.1007/978-3-319-42634-1_16`), §4 Conclusion (`paper.tex` L904–908): **`MCHC(bipartite_tent)` and `MCHC(bipartite_net)` are both `NP`-complete**, completing the full `P` vs. `NP`-complete dichotomy for `MCHC(H)` across all fixed simple (loop-free) undirected graphs `H` (`P` iff `H` is a proper interval bigraph; `NP`-complete otherwise). *(Loops, digraphs, and approximation hardness explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T13:40Z–13:59Z`, `<20m` since G2, live refresh `<1m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `13:58Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md`.
2. **Citation graph refresh (`13:58Z`):** `CR COCOON16` = **`0`**, `OC COCOON16` = **`0`**, `S2 COCOON16` = **`1`**, `S2 ARXIV:1602.07827` = **`1`** (all unchanged; prior Gate 2 at `13:40Z` inspected ALL `1 + 65 + 25 + 26` S2 titles across *COCOON 2016*, *EJC 2008*, *ESA 2012*, *LATIN 2008*!).
3. **Live GitHub Code & Issue/PR Searches (`13:41Z` & `13:58Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1602.07827"`: **`0`** (`13:41Z`).
   - `"bipartite tent" "minimum cost homomorphism"`: **`0`** (`13:41Z`).
   - `"1602.07827" is:issue` / `is:pr`: **`0 / 0`** (`13:58Z`, refreshed!).
   - `"1602.07827"`: `17` (`13:41Z`, GDMC2024 JSON / MovingShapes / Ponent / SearXNG noise).
4. **Prior Gate 2 & Watch Checks (`13:40Z` & `12:55Z` sweeps; `13:55Z` `watch-d-1..3` sweeps in progress):** **Mohammadi Nevisi's 2016 SFU PhD thesis (`summit.sfu.ca/item/16423`)** confirms *"partial dichotomy... complete when the target graph is a tree"*; `novelty_grep` `0/349`, `hexagonmath` `3,652` `0`, `isitsolved` `0` relevant, web `0`, `#1041/#1044/#1045` (`12:55Z` sweeps) `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `13:55Z` watch sweeps (`@watch-d-1..3`, `#1102/#1104/#1105`) are currently running and have not yet posted.
- Springer-paywalled *COCOON 2016* `LNCS` chapter PDF (vs. verbatim `1602.07827v3` dated Aug 22, 2016, *after* the July 2016 conference), non-arXiv items among the `65` *EJC 2008* citers, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
