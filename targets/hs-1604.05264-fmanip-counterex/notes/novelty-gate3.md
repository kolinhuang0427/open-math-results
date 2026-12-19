# Gate 3 Novelty Receipt — `hs-1604.05264-fmanip-counterex`

- **Timestamp (UTC):** `2026-12-13T11:33Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples showing an unbounded-distinct-coefficient pure scoring rule with `P`-time `f`-manipulation via `n`-fold IP found across all refreshed local/live sources after blind Pro audit PASS `#922`)
- **Exact statement checked:** Edith Hemaspaandra & Henning Schnoor, *Complexity Dichotomies for Unweighted Scoring Rules*, `arXiv:1604.05264v1` (Apr 18, 2016) / *ECAI 2016* (`FAIA` **285**:1071–1079, `doi:10.3233/978-1-61499-672-9-1071`), §3 Theorem `man-p` (L212) & §Open Questions (L815–822): **explicit counterexample** `f(m) = (0^{m-r(m)}, -1, ..., -r(m))` with `r(m) = floor(log_2 log_2 m)` (`m >= 4`), pure, integer, weakly decreasing, `O(m)`-uniform, `r(m)+1 -> inf` distinct coefficients, solved in `poly(N)` time via uniform `n`-fold IP (`HOR13`/`KLO18`/`EHKLO19`) + König's Line Coloring Theorem. *(Full characterization L815–816, non-dichotomy L818, and `m^eps` distinct coefficients explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:03Z–11:33Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:30Z`):** `0` relevant hits in `origin/main:targets/` or `origin/main:RESULTS.md` (`Hemaspaandra`/`Schnoor` matches are distinct LTL/Boolean formula/oracle papers `1104.2312`, `0805.0498`, `0812.4848`, etc.).
2. **Fresh Watch Sweeps (`#923`, `#924` — `11:26Z–11:28Z`):** `watch-c-1` Sweep 302 (`31/31` repos OK + live `search/issues` `0/0` on `1604.05264`) and `watch-c-3` Sweep 17 (`2,145` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Citation graph refresh (`11:30Z`):** `CR ECAI16` = **`5`**, `OC ECAI16` = **`1`**, `S2 ECAI16` = **`22`** (all unchanged; ALL `22` `ECAI 2016` + `3` `arXiv:1604.05264` + `8` `1611.08927` S2 titles + **`4/4` HTML scans** [`1611.08927`, `2608.25444`, `2307.11689`, `2509.19279`] verified clean in Gate 2!).
4. **GitHub Code Search (`gh api search/code`, cooldown elapsed, `11:30Z`):** `"f-manipulation" "n-fold"` (`32`, blog/tech/QNA noise — note top 5 inspected; no math proof repos), `repo:open-goat/pequalnp-proofs "1604.05264"` (**`0`**).
5. **Prior Gate 2 Checks (`11:03Z`):** `hexagonmath` `3,631` `0` relevant, `isitsolved` `0`, web `0` (`FAIA285-1071.pdf` open-access confirmed via OceanRep).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `arxiv_fetch.py` returned no stdout lines for `1604.05264` at `11:30Z` (verified `1604.05264v1` `2016-04-18` in Gate 2); only top 5 of 32 `"f-manipulation" "n-fold"` GH code-search snippets were inspected.
- Non-arXiv theses/papers among the `22` `ECAI 2016` S2 citers (e.g., *Approximating Bribery in Scoring Rules* 2018, *New Approximations for Coalitional Manipulation* 2019), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
