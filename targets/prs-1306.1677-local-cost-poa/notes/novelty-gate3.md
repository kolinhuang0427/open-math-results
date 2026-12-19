# Gate 3 Novelty Receipt — `prs-1306.1677-local-cost-poa`

- **Timestamp (UTC):** `2026-12-13T07:41Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `PoA_conn(n) = Theta(n^{1/3})` or `PoA_gen(n) = Theta(n^{1/2})` proofs for the local-cost swap network creation game found across all refreshed local/live sources after blind Pro audit PASS `#536`)
- **Exact statement checked:** Sotiris Nikoletseas, Panagiota N. Panagopoulou, Christoforos Raptopoulos, & Paul G. Spirakis, *On the Structure of Equilibria in Basic Network Formation*, `arXiv:1306.1677v1` / *FCT 2013* (`10.1007/978-3-642-40164-0_25`) / *Theoret. Comput. Sci.* (2015, `doi:10.1016/j.tcs.2015.03.029`), §4 `FCT_7-6-13.tex` L429: **tight Price of Anarchy bounds (`PoA_conn(n) = Theta(n^{1/3})`, `PoA_gen(n) = Theta(n^{1/2})`) for `gamma_G(u) = sum_{v in N(u)} deg(v)`**.

## Fresh Gate 3 Checks Run (`2026-12-13T07:15Z–07:41Z`, `<1h` old)

1. **`origin/main` dedup (`git fetch origin main`, `07:40Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1306.1677`, `prs-`, or `local-cost`.
2. **Fresh Watch Sweeps (`#511`, `#512`, `#520` — `07:20Z–07:31Z`):** `watch-c-1` Sweep 294 (`31/31` GitHub repos OK + live `search/issues` `0/0` on `1306.1677`), `watch-c-2` (`3,592` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 9 (`1,975` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`07:40Z`):** `1306.1677v1` (`2013-06-07T09:57:29Z`) remains latest version.
4. **Citation graph refresh (`07:40Z`):** `CR TCS15` = **`9`**, `OC TCS15` = **`8`**, `S2 TCS15` = **`16`**, `OC FCT13` = **`4`** (all unchanged; ALL 16 titles + HTML scans of all 4 arXiv citers `2503.11990`, `2304.12795`, `2012.14254`, `1505.03718` clean in Gate 2).
5. **GitHub Code Search (`gh api search/code`, `07:15Z–07:40Z`):** `"1306.1677" "price of anarchy"` (`2`, metadata), `"10.1016/j.tcs.2015.03.029"` (`0`), `"local cost" "swap equilibrium" "PoA"` (`0`), `repo:open-goat/pequalnp-proofs "1306.1677"` (`0`), `repo:openai/math "Basic Network Formation"` (`0`).
6. **Fresh Web Search (`google_search`, `07:40Z`):** `"10.1016/j.tcs.2015.03.029" OR "1306.1677" "n^{1/3}" OR "sqrt(n)" OR "threshold graph"` -> `0` results.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Paywalled *TCS* 2015 final PDF (`10.1016/j.tcs.2015.03.029`, vs. verbatim `arXiv:1306.1677v1`) and non-arXiv 2014–2016 theses/chapters (*The price of anarchy in network creation* 2014, *On Network Formation Games with Heterogeneous Players* 2016) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
