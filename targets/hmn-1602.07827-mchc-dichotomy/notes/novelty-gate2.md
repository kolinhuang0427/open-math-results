# Gate 2 Novelty Receipt — `hmn-1602.07827-mchc-dichotomy`

- **Timestamp (UTC):** `2026-12-13T13:43Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1082`: **ZERO prior `NP`-completeness or `P`-time resolutions of `MCHC(H)` for `bipartite_tent` or `bipartite_net`** found across *COCOON 2016* `10.1007/978-3-319-42634-1_16` [`CR=0, OC=0, S2=1`], `S2 ARXIV:1602.07827` [`1`], *EJC 2008* `10.1016/j.ejc.2007.11.012` [`CR=35, OC=37, S2=65`], *ESA 2012* [`S2=25`], *LATIN 2008* [`S2=26`], **Mohammadi Nevisi's 2016 SFU PhD thesis (`summit.sfu.ca/item/16423`)**, `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/349`], `hexagonmath` [`3,652`], `isitsolved`, **live `gh api search/code` & `search/issues` (ZERO 429s — `0/0/0/0`!)**, and web search!)
- **Exact statement checked:** Pavol Hell & Mayssam Mohammadi Nevisi, *Minimum Cost Homomorphisms with Constrained Costs*, `arXiv:1602.07827v3` (Aug 22, 2016) / *COCOON 2016* (`LNCS`, `doi:10.1007/978-3-319-42634-1_16`), §4 Conclusion: **`MCHC(bipartite_tent)` and `MCHC(bipartite_net)` are both `NP`-complete**, completing the full `P` vs. `NP`-complete dichotomy for `MCHC(H)` across all fixed simple (loop-free) undirected graphs `H` (`P` iff `H` is a proper interval bigraph; `NP`-complete otherwise). *(Loops, digraphs, and approximation hardness explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`13:40Z`), `novelty_grep.py` (`0/349`), `isitsolved_watch.py` (`0` relevant), & `hexagonmath/works.json` (`3,652` works, `0`):** `0` relevant hits.
2. **Exhaustive Citation Tracking (ALL 4 DOIs + arXiv ID!):**
   - `10.1007/978-3-319-42634-1_16` (*COCOON 2016*): `CR=0, OC=0, S2=1` (2017 *List homomorphism to irreflexive oriented trees*).
   - `S2 ARXIV:1602.07827`: **`1`** (same 2017 paper).
   - `10.1016/j.ejc.2007.11.012` (*EJC 2008*, Gutin–Hell–Rafiey–Yeo): `CR=35, OC=37, S2=65` — ALL `65` titles inspected (`0` `MCHC(H)` resolutions; `2607.10667` is `MinCostCSP` conservative majority approx; `2503.00672` is interval `H`-graph recognition).
   - `10.1007/978-3-642-33090-2_51` (*ESA 2012*): `CR=10, OC=9, S2=25` — ALL `25` titles inspected (`0` relevant).
   - `10.1007/978-3-540-78773-0_16` (*LATIN 2008*): `CR=7, OC=7, S2=26` — ALL `26` titles inspected (`0` relevant).
3. **Author / Thesis Searches (`google_search`, `13:40Z`):**
   - **Mayssam Mohammadi Nevisi PhD Thesis** (*Matrix Partitions of Graphs: Algorithms and Complexity*, SFU, Mar 23, 2016, `https://summit.sfu.ca/item/16423`): abstract confirms only *"a partial dichotomy... complete when the target graph is a tree."*
   - **Hell–Rafiey (2016–2026)** & **`bipartite tent` / `bipartite net` + `MCHC`**: `0` prior resolutions.
4. **Live GitHub Code & Issue/PR Searches (`13:41Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1602.07827"`: **`0`**!
   - `"bipartite tent" "minimum cost homomorphism"`: **`0`**!
   - `"1602.07827" is:issue` / `is:pr`: **`0 / 0`**!
   - `"1602.07827"`: `17` (GDMC2024 JSON, MovingShapes, Ponent, SearXNG noise).

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled *COCOON 2016* `LNCS` chapter PDF (vs. verbatim `1602.07827v3` dated Aug 22, 2016, *after* the July 2016 conference!), non-arXiv items among the `65` *EJC 2008* citers, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
