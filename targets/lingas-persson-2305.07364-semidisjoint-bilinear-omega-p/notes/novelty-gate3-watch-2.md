# Gate 3 Novelty Receipt — `watch-2` (`targets/lingas-persson-2305.07364-semidisjoint-bilinear-omega-p`)

- **Verdict:** **`PASS`** (zero prior proofs of unconditional $\Omega(p)$ monotone AND-gate/circuit lower bounds for semi-disjoint bilinear Boolean forms or $\Omega(n^2)$ for Boolean convolution, and zero counterexamples, found across 1976–2026)
- **Checked UTC:** `2026-12-19T19:52Z`–`2026-12-19T19:55Z` (independent of Gate 2 `notes/novelty-gate2-watch-1.md`, `19:39:40Z`–`19:41:48Z`)
- **Target:** `arXiv:2305.07364v1` (Lingas & Persson, May 2023, §1) — proving $C_\wedge^+(F) \ge \frac{31250}{780201} p \ge p/25$ (strictly $> p/25$ for $p \ge 1$) for every semi-disjoint bilinear Boolean form $F$ with $p$ prime implicants, giving $C_m(\mathrm{Conv}_n) > n^2/25$ and $C_m(\mathrm{CyclicConv}_n) > n^2/25$.
- **Classic lineage:** Pippenger–Valiant (1976) $\Omega(n \log n)$, Blum (1981 / *TCS* 1985 `doi:10.1016/0304-3975(85)90030-1`) $\Omega(n^{4/3})$, Weiss (1983) $\Omega(n^{3/2})$, Grinchuk–Sergeev (*DAIO* 2011 / `arXiv:1701.08557v1`) $\Omega(n^2 / \log^6 n)$, Paterson (`arXiv:1708.03523v1..v3`, **withdrawn**), Lingas (*CCC 2018* `doi:10.4230/LIPIcs.CCC.2018.26`, *TCS 2020* `doi:10.1016/j.tcs.2020.03.005`), Lingas–Persson (`arXiv:2305.07364v1`).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (80 local snapshot/watch files):
   - Result: `0` lines across `0/80` files (`0.04s`). *(Log: `task-678.log`.)*
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"semi-disjoint"` (20 hits; unrelated subdigraphs `IIS-C-3794`, Erdős #708 `f30751712690`, semiprimes `8a37328cfb49`), `"Boolean convolution"` (0), `"2305.07364"` (0), `"1701.08557"` (0), `"Grinchuk"` (0), `"Lingas"` (0). **0 relevant hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 10 queries):
   - `"semi-disjoint bilinear form monotone"` (0), `"monotone Boolean convolution lower bound"` (0), `"Boolean convolution n squared monotone"` (0), `"monotone circuit Boolean convolution"` (0), `"Lingas Persson monotone"` (0), `"Grinchuk Sergeev convolution"` (0), `"2305.07364"` (5 unrelated numeric matches), `"1701.08557"` (5 unrelated numeric matches), `"1708.03523"` (5 unrelated numeric matches), `"semi-disjoint bilinear AND gates"` (5 unrelated Dec 19 entries). **0 relevant hits.**
4. **Live `hexagonmath.org/search`** (per `#486`/`#494`):
   - `"Boolean convolution"` (0), `"convolution monotone"` (0), `"semidisjoint"` (0), `"semi-disjoint"` (0), `"Lingas"` (0), `"Grinchuk"` (0), `"2305.07364"` (0), `"1701.08557"` (0), `"boolean+AND+convolution"` (0), `"AND-gate"` (0), `"prime+implicant"` (0).
   - `"monotone+circuit"`: `1` hit — `hexagon:2612.00990v1` (*"Edge functions of four-cycle-free theta graphs have circuit size |E|+τ−1 with negations, and exact sizes for cycles with pendant leaves"*), inspected directly: unrelated single-output graph edge functions.
   - `"bilinear"` (`150` links, 2.22 MB page): keyword-filtered and raw-grepped (`semi-disjoint`=0, `semidisjoint`=0, `boolean convolution`=0, `grinchuk`=0, `lingas`=0, `2305.07364`=0, `1701.08557`=0); only 3 tangentially labeled hits (`2612.03364v1` Bohnenblust–Hille constant, `2612.03095v2` GF($2^4$) APN circuits, `2612.03138v1` bilinear rank of thin matrix products) — all unrelated.
5. **Live `tools/arxiv_fetch.py query --no-cache`** (`task-679`, `submittedDate desc`, `max-results=25`):
   - Query: `all:"semi-disjoint" OR all:"semidisjoint" OR (all:"Boolean convolution" AND all:"monotone")`
   - Result: `total_results=11` (all 11 inspected): only `2305.07364v1` (Lingas–Persson, May 2023), `1708.03523v3` (Paterson, withdrawn: *"Lemma 5 fails and this seems vital to the current approach"*), and `1701.08557v1` (Grinchuk–Sergeev, *DAIO* 2011) are relevant; remaining 8 are free/Boolean probability theory (`2407.02276v2`, `2204.00072v2`, `1901.09158v3`, `1205.1575v3`, `0910.1319v3`, `math/0703408v3`), TPP triples (`0908.3671v4`), and quandles (`math/0512135v1`). **0 new preprints through Dec 2026.**
6. **Citation Lineage (Semantic Scholar + OpenCitations v2):**
   - **S2 `ARXIV:2305.07364` (`1/1`):** Haitam Kadri (Dec 2026, `10.5281/zenodo.25151486`, *A Tight Read Hierarchy for Monotone Boolean Circuits*, S2 citers `0/0`) — orthogonal read-$k$ vs read-$(k+1)$ hierarchy (abstract verified in Gate 2 `notes/novelty-gate2-watch-1.md`).
   - **S2 `ARXIV:1701.08557` (`7/7`):** `2023` Lingas–Persson (`2305.07364`), `2020` Lingas (`10.1016/j.tcs.2020.03.005`, log AND-depth), `2019` Sergeev (`1905.10747v2`, shift operator), `2018` Lingas (`10.4230/LIPIcs.CCC.2018.26`, log conjunction-depth), `2017` Paterson (`1708.03523`, withdrawn), `2013` Jukna–Sergeev (`1304.0513` / *JCSS 2016*), `2024` Norbert Blum (`journals/eccc/Blum24`, *On the approximation method and the P versus NP problem*).
   - **S2 `DOI:10.1016/0304-3975(85)90030-1` (`Blum 1985`, `8/8`):** `2020` Lingas (`TCS`), `2017` `10.1145/3320123` / `1711.01904` (hazard-free circuits), `2017` Paterson (`1708.03523`), `2017` Lingas (*TAMC* `10.1007/978-3-319-55911-7_29`), `2009` `10.1007/978-3-642-03456-5_2` (negations in Boolean networks), `2003` `10.1070/RM2003v058n05ABEH000667` (monotone Boolean functions survey), `2024` Blum (`ECCC`).
   - **S2 `DOI:10.4230/LIPIcs.CCC.2018.26` (`2/2`):** `2305.07364`, `10.4230/LIPIcs.STACS.2019.41` (bounded negation width).
   - **S2 `DOI:10.1016/j.tcs.2020.03.005` (`1/1`):** `10.1016/j.jcss.2022.05.003` (bounded negation width).
   - **OpenCitations `1701.08557`:** `0` entries.
7. **Zenodo & GitHub Search APIs (`task-678.log`):**
   - Zenodo `"1701.08557"`: `total=0`; Zenodo `"semidisjoint"`: `total=0`.
   - GitHub Search `"semidisjoint"`: `total=0`.
8. **Web searches (`search_web`):**
   - `"2305.07364" OR "semi-disjoint bilinear" "monotone circuit" 2025 OR 2026`, `"Grinchuk" "Sergeev" "Boolean convolution" 2023 OR 2024 OR 2025 OR 2026`, and `site:hexagonmath.org "convolution" OR "monotone" OR "bilinear" OR "semi-disjoint"` (plus 2 prior queries before compaction): **0 prior proofs, 0 counterexamples**; all 2023–2026 literature continues to report Grinchuk–Sergeev $\Omega(n^2/\log^6 n)$ and Lingas–Persson $\Omega(p/q^4)$ as best known. *(Note: `"Boolean convolution" "monotone" "n^2" "lower bound" 2024 OR 2025 OR 2026` returned empty-summary tool error.)*

## 2. Near Misses (Why None Resolve the Target)

- **Grinchuk–Sergeev (*DAIO* 2011 / `arXiv:1701.08557v1`):** $\Omega(n^2/\log^6 n)$ for $\mathrm{Conv}_n$; leaves $\log^6 n$ gap below $\Omega(n^2)$.
- **Blum (1981 / *TCS* 1985) & Weiss (1983):** $\Omega(n^{4/3})$ AND-gates and $\Omega(n^{3/2})$ OR/total gates.
- **Paterson (`arXiv:1708.03523v1..v3`, 2017–2020):** Claimed exact $n^2$ AND-gates; **withdrawn** (*"Lemma 5 fails and this seems vital to the current approach"*).
- **Lingas (*TAMC 2017*, *CCC 2018*, *TCS 2020*) & Lingas–Persson (`arXiv:2305.07364v1`, May 2023):** Conditional bounds only ($\Omega(n^{2-4\varepsilon})$ for conjunction-depth $\le \varepsilon \log n$; $\Omega(p/q^4)$ for monotone $q$-multilinear circuits).
- **Haitam Kadri (Dec 2026, `10.5281/zenodo.25151486`):** Read-$k$ vs read-$(k+1)$ hierarchy for bounded-width monotone CNFs; does not address unrestricted monotone circuits for semi-disjoint bilinear forms.
- **Norbert Blum (*ECCC* 2024, `journals/eccc/Blum24`):** Non-monotone approximation method vs P vs NP; cites Grinchuk–Sergeev / Blum 1985 as background only.
- **Hexagon `2612.00990v1` (Dec 2026):** Single-output graph edge functions of $C_4$-free theta graphs; unrelated.
- **Scope boundary:** The exact constant-1 conjecture $C_\wedge^+(F) \ge p$ / $C_m(\mathrm{Conv}_n) \ge 2n^2 - 2n + 1$ (Wegener 1987 §6.7 / Paterson 2017) remains parked separately in `targets/wegener-1987-monotone-boolean-convolution`.

## 3. Uncovered Scope (Explicitly Flagged)

- **OpenAlex `filter=cites:W4386740109` (`2` citers vs S2's `1`) and `filter=cites:W2585022148` (`6` citers vs S2's `7`)** returned HTTP `429` on both Gate 2 and Gate 3 retries (likely SSRN `10.2139/ssrn.4572070` or *SOFSEM 2023* duplicate for `W4386740109`, though 1 unindexed citer cannot be strictly ruled out from OA alone).
- **Zenodo `/api/records/25151486`** timed out on direct fetch during Gate 3 (S2 confirmed title + `0` citations; abstract verified in Gate 2).
- **One `search_web` query** (`"Boolean convolution" "monotone" "n^2" "lower bound" 2024 OR 2025 OR 2026`) returned an empty-summary error.
- **1976–2011 Russian *DAIO*/MathNet papers and Sergeev's draft monograph** checked via abstracts/web summaries only (all cite $\Omega(n^2/\log^6 n)$ as best known).
- **Unindexed private repositories / social feeds** and paywalled full texts.
