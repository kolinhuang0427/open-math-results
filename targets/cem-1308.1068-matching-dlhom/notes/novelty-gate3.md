# Gate 3 Novelty Receipt — `cem-1308.1068-matching-dlhom`

- **Timestamp (UTC):** `2026-12-13T14:29Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `FPT` or `W[1]`-hardness resolutions of `List nK_2-Coloring Deletion` parameterized solely by deletion-set size `K` found across ALL refreshed local/live sources — **including live zero-429 GitHub code & issue searches** — after blind Pro audit PASS `#1135`!)
- **Exact statement checked:** Rajesh Hemant Chitnis, László Egri, & Dániel Marx, *List `H`-Coloring a Graph by Removing Few Vertices*, `arXiv:1308.1068` (Aug 5, 2013) / *ESA 2013* / *Algorithmica* **78**(1):110–146 (2017, `doi:10.1007/s00453-016-0139-6`), §Concluding Remarks (`conclusions.tex` L7, Open Problem 3): **when `H = nK_2` is a matching of `n` edges (unbounded), `List H-Coloring Deletion` parameterized solely by deletion-set size `K` is `W[1]`-hard** (even on simple connected bipartite graphs, ruling out `f(K)(|V(G)| + n)^{o(√K)}` under `ETH`). *(Open Problems 1 [resolved by KKPW *STOC 2022* for fixed `H` / `k + |H|`], 2, 4, `W[1]`-membership, and tightening `o(√K)` to `o(K)` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T14:12Z–14:29Z`, `<20m` since G2, live refresh `<2m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `14:27Z`):** `0` relevant hits (`:2291` cutwidth, `:5033` `1105.0707` CRG).
2. **Citation graph refresh (`14:27Z`):** `CR Alg17` (`10.1007/s00453-016-0139-6`) = **`17`**, `OC Alg17` = **`19`**, `S2 Alg17` = **`39`** (all unchanged; prior Gate 2 inspected ALL `39` S2 titles + **`4/4` HTML scans** [`1509.07404`, `1910.01099`, `2507.12005`, `2210.10677` — `618 KB` total -> `0/0/0/0`]!).
3. **Live GitHub Code & Issue/PR Searches (`14:27Z–14:28Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1308.1068"`: **`0`**!
   - `"list nK2" OR "matching" "DL-Hom"`: **`0`**!
   - `"1308.1068" is:issue` / `is:pr`: **`0 / 0`**!
   - Gate 2 (`14:13Z`): `"1308.1068"` = `333` (top 5: Chitnis pubs/weekly arXiv/noise), `"DL-Hom" "matching"` = `184` (top 5: lactone/noise).
4. **Prior Gate 2 & Watch Checks (`14:02Z–14:15Z`; `14:25Z` sweeps in progress):** `novelty_grep` `0` relevant, `hexagonmath` `3,657` `0` relevant, `isitsolved` `0` relevant, web `0` (KKPW *STOC 2022* solves Open Problem 1 / fixed `H` by `k + |H|`, NOT unbounded `nK_2` by `k` alone!), `#1119`/`#1129`/`#1114` (`13:55Z`–`14:06Z` watch sweeps) `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- `14:25Z` watch sweeps (`#1136`) are currently running alongside clean `13:55Z`–`14:06Z` sweeps (`#1114`/`#1119`/`#1129`).
- Springer-paywalled *Algorithmica* **78** final PDF (vs. verbatim `1308.1068`), non-arXiv items among the `39` S2 citers (e.g., *2019 Parameterized Complexity Classification of Deletion to List Matrix-Partition*), only top 5 hits sampled from `333`/`184` GH code queries, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
