# Gate 2 Novelty Receipt — `cem-1308.1068-matching-dlhom`

- **Timestamp (UTC):** `2026-12-13T14:15Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1118`: **ZERO prior `FPT` or `W[1]`-hardness resolutions of `List nK_2-Coloring Deletion` parameterized solely by deletion size `K`** found across *Algorithmica* **78**(1):110–146 (`doi:10.1007/s00453-016-0139-6`, `CR=17, OC=19, S2=39`), *ESA 2013* (`10.1007/978-3-642-40450-4_27`, `CR=4, OC=3`), **`4/4` full-text arXiv HTML scans**, `Kim–Kratsch–Pilipczuk–Wahlström` (*STOC 2022* flow augmentation), `origin/main` & `RESULTS.md`, `hexagonmath` [`3,657`], `isitsolved`, `novelty_grep.py`, `gh api search/code` & `search/issues`, and web search!)
- **Exact statement checked:** Rajesh Hemant Chitnis, László Egri, & Dániel Marx, *List `H`-Coloring a Graph by Removing Few Vertices*, `arXiv:1308.1068` (Aug 5, 2013) / *ESA 2013* / *Algorithmica* **78**(1):110–146 (2017, `doi:10.1007/s00453-016-0139-6`), §Concluding Remarks (`conclusions.tex` L7, Open Problem 3): **when `H = nK_2` is a matching of `n` edges (unbounded), `List H-Coloring Deletion` parameterized solely by deletion-set size `K` is `W[1]`-hard** (even on simple connected bipartite graphs, ruling out `f(K)(|V(G)| + n)^{o(√K)}` under `ETH`). *(Open Problems 1 [resolved by KKPW *STOC 2022* for fixed `H` / `k + |H|`], 2, 4, `W[1]`-membership, and tightening `o(√K)` to `o(K)` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`14:12Z`), `novelty_grep.py` (`0` relevant; `:2291` cutwidth & `:5033` `1105.0707` CRG), `isitsolved_watch.py` (`0` relevant), & `hexagonmath/works.json` (`3,657` works, `0` relevant):** `0` relevant hits.
2. **Exhaustive Citation Tracking (ALL 2 DOIs — `39` S2 citers inspected!):**
   - `10.1007/s00453-016-0139-6` (*Algorithmica* 2017): `CR=17, OC=19, S2=39` (`scout-b-3` also inspected `39/39` `S2 ARXIV:1308.1068` titles in Gate 1).
   - `10.1007/978-3-642-40450-4_27` (*ESA 2013*): `CR=4, OC=3` (`S2 DOI` `404`).
   - **Full-text HTML scanned (`4` highest-risk citers — `618 KB` total):**
     - `1509.07404` (`114 KB`, min-max multiway cut & list digraph hom): **`0` hits**.
     - `1910.01099` (`108 KB`, edge-coloured/signed graph hom modification): **`0` hits**.
     - `2507.12005` (`135 KB`, kernelization for list `H`-coloring by VC): **`0` hits**.
     - `2210.10677` (`261 KB`, *ESA 2024* `LIPIcs.ESA.2024.39` deleting edges & vertices): **`0` hits**.
3. **GitHub Code & Issue/PR Searches (`14:13Z`):**
   - `"1308.1068" is:issue` / `is:pr`: **`0 / 0`**.
   - `"1308.1068"`: `333` (top 5: Chitnis `publications.html`, weekly arXiv, seismik/vic_elec noise).
   - `"DL-Hom" "matching"`: `184` (top 5: `N-decanoyl-DL-Homoserine_Lactone.md`, wallpaper/fips/astro noise).
4. **Web Search (`google_search`, `14:12Z`):** 3 queries covering `List H-Coloring a Graph by Removing Few Vertices matching FPT/W[1]-hard`, `1308.1068/DL-Hom nK2`, `KKPW STOC 2022` -> `0` prior resolutions (KKPW *STOC 2022* explicitly resolves Open Problem 1 / `Chain SAT` for fixed `H` parameterized by `k + |H|`, NOT unbounded `nK_2` by `k` alone!).

## Coverage Gaps (re-check at Gate 3)
- `repo:open-goat/pequalnp-proofs "1308.1068"` hit `gh api search/code` secondary `429` (`~95s` at `14:13Z`) — **re-run at Gate 3!**
- `S2 ARXIV:1308.1068` & `2104.08469` hit transient `429` (covered by `S2 DOI=39` + Gate 1 `39/39` + KKPW *STOC 2022* summary verified via web).
- Springer-paywalled *Algorithmica* **78** final PDF (vs. verbatim `1308.1068`), non-arXiv items among the `39` S2 citers (e.g., *2019 Parameterized Complexity Classification of Deletion to List Matrix-Partition*), only top 5 hits sampled from the `333`/`184` GH code queries, `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
