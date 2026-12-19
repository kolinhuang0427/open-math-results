# Gate 2 Novelty Receipt — `prs-1306.1677-local-cost-poa`

- **Timestamp (UTC):** `2026-12-13T07:17Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (no prior `PoA_conn(n) = Theta(n^{1/3})` or `PoA_gen(n) = Theta(n^{1/2})` proof for the local-cost swap network creation game found in any searched source; live arXiv API confirms `1306.1677v1`, *TCS* 2015 `10.1016/j.tcs.2015.03.029` [`CR` `9`, `OC` `8`, `S2` **`16`**] & *FCT 2013* `10.1007/978-3-642-40164-0_25` [`CR` `4`, `OC` `4`] checked, ALL `16` S2 citers inspected by title + HTML scans of all `4` arXiv citers, `origin/main`, `hexagonmath` [`3,581`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search all checked)
- **Exact statement checked:** Sotiris Nikoletseas, Panagiota N. Panagopoulou, Christoforos Raptopoulos, & Paul G. Spirakis, *On the Structure of Equilibria in Basic Network Formation*, `arXiv:1306.1677v1` / *FCT 2013* (LNCS 8070, pp. 253–264, `doi:10.1007/978-3-642-40164-0_25`) / *Theoret. Comput. Sci.* (2015, `doi:10.1016/j.tcs.2015.03.029`), §4 `FCT_7-6-13.tex` L429: **tight Price of Anarchy bounds for the local-cost swap game (`gamma_G(u) = sum_{v in N(u)} deg(v)`)** — `PoA_conn(n) = Theta(n^{1/3})` and `PoA_gen(n) = Theta(n^{1/2})`.

## Sources & Exact Queries Run

1. **`origin/main` dedup (`git fetch origin main`, `07:15Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`fotakis-spirakis-tr98-031-clique-partition-hc` is unrelated).
2. **`novelty_grep.py` (`282` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,581` works, `07:15Z`):** `novelty_grep.py` `0` lines; `isitsolved` `0` relevant hits (`local cost` returns unrelated Gaussian/tensor/shortest-paths/Reed-partition hits); `hexagonmath` `1` FP (`2612.01015`, Volterra minimax).
3. **Live arXiv API (`07:15Z`):** `1306.1677v1` (`2013-06-07T09:57:29Z`) remains latest version.
4. **Exhaustive Citation Tracking (`10.1016/j.tcs.2015.03.029`, `10.1007/978-3-642-40164-0_25`, `ARXIV:1306.1677`):**
   - `CR TCS15`: `9`, `OC TCS15`: `8`, `S2 DOI:10.1016/j.tcs.2015.03.029/citations`: **`16`**; `S2 ARXIV:1306.1677/citations`: same **`16`**.
   - `CR FCT13`: `4`, `OC FCT13`: `4` (`S2 DOI` `404`).
   - **HTML scanned (`ALL 4` arXiv citers):** `2503.11990` (*goodness-of-fit test for sparse networks*), `2304.12795` (*diameter of sum basic equilibria*), `2012.14254` (*structure of equilibria for Fabrikant NCG*), `1505.03718` (*Stars and Celebrities*, different celebrity-weight/critical-distance model) — **ALL `4` gave `0` hits** for `1306.1677`, `local cost`, `sum of.*degrees`, `threshold graph`, and `n^{1/3}`!
   - Remaining 12 non-arXiv titles (*Max Celebrity Games*, *Celebrity games*, *On Network Formation Games with Heterogeneous Players*, *On selfish network creation*, *On Bipartite Sum Basic Equilibria*, *Efficient Equilibrium Concepts*, *Rationality Authority*, *The price of anarchy in network creation*, IoT review `PMC8198603`, Maria Serna survey): all distinct models (sum basic distance / Fabrikant edge-price / celebrity distance).
5. **GitHub Code Search (`gh api search/code`, `07:15Z`):** `"1306.1677"` (`total: 131`, molecular `.xyz`/prediction data/`arxiv_meta`); `"On the Structure of Equilibria in Basic Network Formation"` (`5`, bibs/stats); `"Nikoletseas" "price of anarchy" "threshold"` (`9`, bibs); `repo:open-goat/pequalnp-proofs "1306.1677"` (`0`); `repo:openai/math "Basic Network Formation"` (`0`).
6. **Web Search (`google_search`, `07:15Z–07:16Z`):** `"1306.1677" OR "On the Structure of Equilibria in Basic Network Formation"`, `"Nikoletseas" "Panagopoulou" "Raptopoulou" "Spirakis" "price of anarchy" OR "FCT"`, `"network formation" "swap equilibrium" "threshold graph" "price of anarchy" "n^{1/3}" OR "sqrt(n)"`, `"10.1016/j.tcs.2015.03.029"`, `"Max Celebrity Games"`, `"On Network Formation Games with Heterogeneous Players"`, `"Efficient Equilibrium Concepts in Non-cooperative Network Formation"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Paywalled *TCS* 2015 final PDF (`10.1016/j.tcs.2015.03.029`, vs. verbatim `arXiv:1306.1677v1`) and non-arXiv 2014–2016 theses/chapters (*The price of anarchy in network creation* 2014, *On Network Formation Games with Heterogeneous Players* 2016) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
