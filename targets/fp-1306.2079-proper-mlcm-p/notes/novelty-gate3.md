# Gate 3 Novelty Receipt — `fp-1306.2079-proper-mlcm-p`

- **Timestamp (UTC):** `2026-12-13T08:57Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior polynomial-time exact algorithms for general `Proper-MLCM-P` on orientably embedded graphs found across all refreshed local/live sources after blind Pro audit PASS `#668`)
- **Exact statement checked:** Martin Fink & Sergey Pupyrev, *Metro-Line Crossing Minimization: Hardness, Approximations, and Tractable Cases*, `arXiv:1306.2079v3` / *GD 2013* (LNCS 8242:328–339, `doi:10.1007/978-3-319-03841-4_29`), §Conclusion Open Problem 3 (`L1349`): **`Proper-MLCM-P` is solvable exactly in strongly polynomial time `O((|V|+|E|)^2 |L|^4)` on every graph with a fixed orientable embedding**. *(`Proper-MLCM` without periphery condition, Open Problems 1–2, non-orientable embeddings, and non-simple lines explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T08:30Z–08:57Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `08:56Z`):** Only unrelated `finkel-0809.1812-regular-omega-power-sigma2`; **`0` hits** for `1306.2079`, `MLCM`, `metro-line`, or `Pupyrev`.
2. **Fresh Watch Sweeps (`#626`, `#627`, `#630` — `08:24Z–08:27Z`; `08:55Z` sweeps in progress):** `0` collisions across `31/31` repos, `3,593` `hexagonmath` works, `2,013` `WATCHLIST.md` URLs.
3. **Live arXiv API (`08:56Z`):** `1306.2079v3` (`2013-06-18T17:17:50Z`) remains latest version.
4. **Citation graph refresh (`08:56Z`):** `OC GD13` = **`8`**, `S2 1306.2079` = **`22`** (all unchanged; ALL 22 titles + `5/5` arXiv HTML scans `2612.06797`, `2302.14213`, `1909.10173`, `1710.02226`, `1608.08027` gave `0/0/0/0` in Gate 2; `2508.19935` HTML URL returned a 5,384-byte stub with `0` hits — Eppstein's Sept 2025 blog confirmed `2508.19935` visualizes treewidth decompositions on trees).
5. **GitHub Code Search (`gh api search/code`, `08:30Z–08:56Z`):** `"1306.2079" "min-cut"` (`0`), `"978-3-319-03841-4_29"` (`1`, `dblp.yaml`), `"Proper-MLCM-P"` (`0`), `repo:open-goat/pequalnp-proofs "1306.2079"` (`0`).
6. **Fresh Web Search (`google_search`, `08:56Z`):** `"Proper-MLCM" OR "MLCM-P" "Fink" "Pupyrev" "min-cut" OR "submodular" OR "orientable"` (only unrelated `Edge Routing with Ordered Bundles`).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `CR GD13` returned HTTP `429` at Gate 3 (`CR` = `9` at Gate 2; `OC` `8` and `S2` `22` succeeded).
- `2508.19935` PDF (HTML URL returned a 5.4 KB stub; covered via Eppstein's Sept 2025 blog summary), paywalled *GD 2013* LNCS 8242:328–339 final PDF (vs. verbatim `1306.2079v3`), and non-arXiv transit-map theses were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
